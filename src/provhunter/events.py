"""Event schema, JSONL loader and name classes.

One line per event: {"id", "time", "host", "process", "process_name", "action", "object", "object_name",
"object_type"} where process/object are stable entity ids and object_type is process, file or socket.
"""
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

ACTIONS = ("start", "read", "write", "execute", "connect", "send", "delete")


@dataclass(frozen=True)
class Event:
    id: str
    time: float  # days since the start of the log
    host: str
    process: str
    process_name: str
    action: str
    object: str
    object_name: str
    object_type: str


def save(events: list[Event], path: Path) -> None:
    path.write_text("".join(json.dumps(asdict(e)) + "\n" for e in events), "utf-8")


def load(path: Path) -> list[Event]:
    events = []
    for number, line in enumerate(path.read_text("utf-8").splitlines(), 1):
        try:
            event = Event(**json.loads(line))
        except (ValueError, TypeError) as error:
            raise ValueError(f"{path.name} line {number}: {error}") from error
        if event.action not in ACTIONS or event.object_type not in ("process", "file", "socket"):
            raise ValueError(f"{path.name} line {number}: unknown action or object type")
        events.append(event)
    return events


def name_class(name: str, kind: str) -> str:
    """Generalise a name so that one-off file names and addresses do not all look new."""
    if kind == "process":
        return "proc:" + name.rsplit("/", 1)[-1]
    if kind == "socket":
        host, _, port = name.rpartition(":")
        internal = re.match(r"(10\.|192\.168\.|127\.)", host)
        return f"sock:{'internal' if internal else 'external'}:{port}"
    folder, _, leaf = name.rpartition("/")
    folder = re.sub(r"/home/[^/]+", "/home/*", folder)
    extension = leaf.rsplit(".", 1)[-1] if "." in leaf else ""
    return f"file:{'/'.join(folder.split('/')[:3])}:{extension}"
