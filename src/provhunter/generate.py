"""SYNTHETIC provenance logs: ordinary activity, benign look-alikes of attacks, and multi-stage attacks.

Days 0-9 train, 10-13 calibrate (both benign), 14-23 test (attacks on some hosts), 24-29 drift test (new
software appears, with a few more attacks).
"""
import random

from .events import Event

TRAIN, CALIBRATE, TEST, DRIFT = range(0, 10), range(10, 14), range(14, 24), range(24, 30)
HOSTS = ("h1", "h2", "h3", "h4")
USERS = ("ana", "bilal", "chen", "dina")


class _Day:
    def __init__(self, host: str, day: int, rng: random.Random,
                 stealth: bool = False):
        self.stealth = stealth
        self.host, self.day, self.rng = host, day, rng
        self.events: list[Event] = []
        self.malicious: set[str] = set()
        self.clock = 0.0
        self.count = 0
        self.home = f"/home/{rng.choice(USERS)}"

    def process(self, name: str) -> tuple[str, str]:
        self.count += 1
        return f"{self.host}-d{self.day}-p{self.count}", name

    def event(self, process, action: str, name: str, kind: str = "file", entity: str | None = None) -> str:
        self.clock += self.rng.random() * 1e-3
        entity = entity or f"{self.host}-d{self.day}-{kind}:{name}"
        self.events.append(Event(f"{self.host}-d{self.day}-e{len(self.events)}", self.day + self.clock,
                                 self.host, process[0], process[1], action, entity, name, kind))
        return entity

    def start(self, parent, name: str):
        child = self.process(name)
        self.event(parent, "start", name, "process", child[0])
        return child

    def n(self, low: int, high: int) -> range:
        return range(self.rng.randint(low, high))

    # ---- ordinary work -------------------------------------------------------------------------
    def browse(self, shell):
        p = self.start(shell, "/usr/bin/firefox")
        for _ in self.n(2, 6):
            address = f"93.{self.rng.randrange(255)}.{self.rng.randrange(255)}.7:443"
            self.event(p, "connect", address, "socket")
            self.event(p, "write", f"{self.home}/.cache/mozilla/{self.rng.randrange(10**6)}.bin")
        if self.rng.random() < 0.4:
            self.event(p, "write", f"{self.home}/Downloads/{self.rng.randrange(999)}.pdf")

    def edit(self, shell):
        p = self.start(shell, "/usr/bin/libreoffice")
        for _ in self.n(1, 4):
            doc = f"{self.home}/Documents/{self.rng.randrange(40)}.docx"
            self.event(p, "read", doc)
            self.event(p, "write", doc)

    def build(self, shell):
        make = self.start(shell, "/usr/bin/make")
        for _ in self.n(2, 5):
            gcc = self.start(make, "/usr/bin/gcc")
            self.event(gcc, "read", f"{self.home}/src/{self.rng.randrange(30)}.c")
            self.event(gcc, "read", "/usr/include/stdio.h")
            self.event(gcc, "write", f"/tmp/cc{self.rng.randrange(10**5)}.o")
        out = f"{self.home}/src/app"
        self.event(make, "write", out)
        self.event(self.start(shell, out), "read", f"{self.home}/src/input.txt")

    def backup(self, cron):
        p = self.start(cron, "/usr/bin/tar")
        for _ in self.n(3, 7):
            self.event(p, "read", f"{self.home}/Documents/{self.rng.randrange(40)}.docx")
        self.event(p, "write", "/var/backups/home.tar.gz")
        sync = self.start(cron, "/usr/bin/rsync")
        self.event(sync, "read", "/var/backups/home.tar.gz")
        self.event(sync, "connect", "10.0.0.5:22", "socket")
        self.event(sync, "send", "10.0.0.5:22", "socket")

    # ---- benign activity that resembles an attack ----------------------------------------------
    def update(self, cron):
        sh = self.start(cron, "/bin/bash")
        curl = self.start(sh, "/usr/bin/curl")
        self.event(curl, "connect", "151.101.2.9:443", "socket")
        script = f"/tmp/install-{self.rng.randrange(999)}.sh"
        self.event(curl, "write", script)
        run = self.start(sh, "/bin/bash")
        self.event(run, "read", script)
        self.event(run, "execute", script)
        self.event(run, "write", "/usr/local/bin/tool")

    def admin(self, shell):
        sudo = self.start(shell, "/usr/bin/sudo")
        self.event(sudo, "read", "/etc/shadow")
        sh = self.start(sudo, "/bin/bash")
        for _ in self.n(1, 3):
            self.event(sh, "read", self.rng.choice(["/etc/passwd", "/etc/hosts", "/var/log/auth.log"]))
        if self.rng.random() < 0.5:
            ssh = self.start(sh, "/usr/bin/ssh")
            self.event(ssh, "read", f"{self.home}/.ssh/id_rsa")
            self.event(ssh, "connect", "10.0.0.9:22", "socket")

    def new_software(self, shell):  # only in the drift period
        name = self.rng.choice(["/opt/teams/teams", "/opt/code/code", "/opt/agent/telemetry"])
        p = self.start(shell, name)
        for _ in self.n(2, 6):
            self.event(p, "write", f"{self.home}/.config/{name.split('/')[2]}/{self.rng.randrange(999)}.log")
            self.event(p, "connect", f"52.{self.rng.randrange(255)}.1.2:443", "socket")
        helper = self.start(p, "/bin/bash")
        self.event(helper, "read", "/etc/os-release")

    # ---- attack --------------------------------------------------------------------------------
    def attack(self, shell):
        """Malicious document -> shell -> download -> run -> recon -> credential theft -> exfiltration.

        Steps are randomly skipped, and common tools are used on purpose.
        """
        rng = self.rng
        office = self.start(shell, "/usr/bin/libreoffice")
        lure = f"{self.home}/Downloads/{rng.randrange(999)}.docm"
        self.mark(self.event(office, "read", lure))
        sh = self.start(office, "/bin/bash")
        curl = self.start(sh, "/usr/bin/curl")
        c2 = f"{rng.randrange(100, 200)}.{rng.randrange(255)}.3.4:{rng.choice([443, 8080, 4444])}"
        socket_id = self.event(curl, "connect", c2, "socket")
        # stealth: the payload hides under the name of a program that is run every day
        payload = f"{self.home}/.local/bin/firefox" if self.stealth else f"/tmp/.{rng.randrange(10**5)}"
        payload_id = self.event(curl, "write", payload)
        implant = self.start(sh, payload)
        self.event(implant, "execute", payload)
        self.mark(office[0], sh[0], curl[0], socket_id, payload_id, implant[0])
        if rng.random() < 0.8:
            for target in rng.sample(["/etc/passwd", "/etc/hosts", "/proc/net/tcp", "/var/log/auth.log"], 2):
                self.event(implant, "read", target)
        if rng.random() < 0.8:
            self.mark(self.event(implant, "read", f"{self.home}/.ssh/id_rsa"))
        if rng.random() < 0.6:
            stage = f"/tmp/.{rng.randrange(10**5)}.gz"
            self.mark(self.event(implant, "write", stage))
        self.mark(self.event(implant, "connect", c2, "socket"))
        self.event(implant, "send", c2, "socket")
        if rng.random() < 0.5:
            self.event(implant, "delete", payload)

    def mark(self, *entities: str) -> None:
        self.malicious.update(entities)


def day_log(host: str, day: int, seed: int, attacked: bool,
            stealth: bool = False) -> tuple[list[Event], set[str]]:
    rng = random.Random(f"{seed}:{host}:{day}")
    d = _Day(host, day, rng, stealth)
    shell, cron = d.process("/bin/bash"), d.process("/usr/sbin/cron")
    jobs = [d.browse] * rng.randint(1, 4) + [d.edit] * rng.randint(0, 3) + [d.build] * rng.randint(0, 2)
    jobs += [d.admin] * (rng.random() < 0.3)
    if day in DRIFT:
        jobs += [d.new_software] * rng.randint(1, 3)
    if attacked:
        jobs.append(d.attack)
    rng.shuffle(jobs)
    for job in jobs:
        job(shell)
    if rng.random() < 0.7:
        d.backup(cron)
    if rng.random() < 0.15:
        d.update(cron)
    return d.events, d.malicious


def dataset(seed: int, stealth: bool = False) -> dict:
    """{period: [(events, malicious entity ids)]}, one entry per host-day."""
    rng = random.Random(seed)
    attacks = set()
    for period, count in ((TEST, 8), (DRIFT, 4)):
        attacks |= set(rng.sample([(h, d) for h in HOSTS for d in period], count))
    periods = {"train": TRAIN, "calibrate": CALIBRATE, "test": TEST, "drift": DRIFT}
    return {name: [day_log(h, d, seed, (h, d) in attacks, stealth)
                   for d in days for h in HOSTS]
            for name, days in periods.items()}
