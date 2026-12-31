# ruff: noqa: E501  (markup and styles read better unwrapped)
"""Shared page frame: logo, animated 3D header and styles. Pure CSS and SVG: no scripts, no external assets."""

import time

LOGO = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' width='64' height='64'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#e0534a'/><stop offset='1' stop-color='#7a1f1a'/></linearGradient></defs><path d='M32 0l28 16v32L32 64 4 48V16z' fill='url(#g)'/><path fill='none' stroke='#fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M19 20l13 12 14-13M32 32l-10 14M32 32l14 13'/><g fill='#fff'><circle cx='19' cy='20' r='5'/><circle cx='46' cy='19' r='5'/><circle cx='32' cy='32' r='6'/><circle cx='22' cy='46' r='5'/><circle cx='46' cy='45' r='5'/></g></svg>"""
SMALL = LOGO.replace("width='64' height='64'", "width='40' height='40'", 1)
FAVICON = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' width='64' height='64'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='%23e0534a'/><stop offset='1' stop-color='%237a1f1a'/></linearGradient></defs><path d='M32 0l28 16v32L32 64 4 48V16z' fill='url(%23g)'/><path fill='none' stroke='%23fff' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' d='M19 20l13 12 14-13M32 32l-10 14M32 32l14 13'/><g fill='%23fff'><circle cx='19' cy='20' r='5'/><circle cx='46' cy='19' r='5'/><circle cx='32' cy='32' r='6'/><circle cx='22' cy='46' r='5'/><circle cx='46' cy='45' r='5'/></g></svg>"
HERO = """<section class=hero><figure class=pal><span>I smell a new process.</span><svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 160 180' width='160' height='180' role='img' aria-label='Khoji the hound'><ellipse cx='80' cy='171' rx='44' ry='6' fill='#000' opacity='.2'/><g><animateTransform attributeName='transform' type='translate' values='0 0;0 -5;0 0' dur='3.4s' repeatCount='indefinite'/><path d='M42 170c-4-42 10-64 38-64s42 22 38 64z' fill='#b07a48'/><path d='M62 170c0-28 6-42 18-42s18 14 18 42z' fill='#f4e3cf'/><path d='M42 112q38 16 76 0l-4 14q-34 14-68 0z' fill='#7a2e2e'/><ellipse cx='80' cy='70' rx='44' ry='46' fill='#c28a55'/><path d='M42 42C10 46 6 92 20 112c18 2 26-22 30-50zM118 42c32 4 36 50 22 70-18 2-26-22-30-50z' fill='#6e4527'/><ellipse cx='80' cy='90' rx='27' ry='23' fill='#f4e3cf'/><g><circle cx='63' cy='62' r='6' fill='#111827'/><circle cx='65' cy='60' r='2.0' fill='#fff'/><circle cx='97' cy='62' r='6' fill='#111827'/><circle cx='99' cy='60' r='2.0' fill='#fff'/><animate attributeName='opacity' values='1;1;0;1' keyTimes='0;0.94;0.97;1' dur='4.2s' repeatCount='indefinite'/></g><path d='M53 52q10-8 20 0M87 52q10-8 20 0' fill='none' stroke='#6e4527' stroke-width='3.5' stroke-linecap='round'/><ellipse cx='80' cy='82' rx='12' ry='9' fill='#1f1410'/><path d='M80 91v10M68 104q12 9 24 0' fill='none' stroke='#1f1410' stroke-width='3' stroke-linecap='round'/><path d='M40 34c4-22 22-28 40-28s36 6 40 28c-26-10-54-10-80 0z' fill='#5b6b4f'/><path d='M34 36c28-12 64-12 92 0l-3 8c-28-10-58-10-86 0z' fill='#414d39'/><circle cx='80' cy='7' r='5' fill='#414d39'/><g><animateTransform attributeName='transform' type='translate' values='-4 0;4 2;-4 0' dur='2.2s' repeatCount='indefinite'/><path d='M128 146l16 20' stroke='#3b2316' stroke-width='8' stroke-linecap='round'/><circle cx='118' cy='134' r='17' fill='#fde68a' fill-opacity='.3' stroke='#d6453d' stroke-width='5'/></g></g></svg><figcaption>Khoji</figcaption></figure><div class=words><h3>Follow the trail of an attack</h3><span class=badge>Provenance graph</span><span class=badge>Calibrated alarms</span><span class=badge>Every claim cites an event</span></div><div class=scene aria-hidden=true><div class=world><i class=link style='width:89px;transform:translate3d(0px,-62px,0px) rotateY(-155.6deg) rotateZ(35.7deg)'></i><i class=link style='width:87px;transform:translate3d(0px,-62px,0px) rotateY(37.2deg) rotateZ(33.4deg)'></i><i class=link style='width:105px;transform:translate3d(-66px,-10px,30px) rotateY(65.5deg) rotateZ(15.5deg)'></i><i class=link style='width:108px;transform:translate3d(-66px,-10px,30px) rotateY(-16.3deg) rotateZ(21.8deg)'></i><i class=link style='width:96px;transform:translate3d(58px,-14px,-44px) rotateY(-88.3deg) rotateZ(46.7deg)'></i><i class=link style='width:75px;transform:translate3d(-24px,18px,-62px) rotateY(-117.4deg) rotateZ(35.9deg)'></i><i class=link style='width:54px;transform:translate3d(30px,30px,58px) rotateY(50.2deg) rotateZ(29.0deg)'></i><i class=link style='width:110px;transform:translate3d(30px,30px,58px) rotateY(141.2deg) rotateZ(16.9deg)'></i><i class=link style='width:113px;transform:translate3d(0px,-62px,0px) rotateY(-62.7deg) rotateZ(54.6deg)'></i><b class='dot' style='transform:translate3d(0px,-62px,0px)'><u></u></b><b class='dot' style='transform:translate3d(-66px,-10px,30px)'><u></u></b><b class='dot' style='transform:translate3d(58px,-14px,-44px)'><u></u></b><b class='dot' style='transform:translate3d(-24px,18px,-62px)'><u></u></b><b class='dot hot' style='transform:translate3d(30px,30px,58px)'><u></u></b><b class='dot' style='transform:translate3d(-52px,62px,-8px)'><u></u></b><b class='dot hot' style='transform:translate3d(60px,56px,22px)'><u></u></b></div></div></section>"""
CSS = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#111827;--muted:#6b7280;--line:#e5e7eb;--accent:#e0534a;--ok:#047857;--ok-bg:#ecfdf5;--warn:#b45309;--warn-bg:#fffbeb;--bad:#b91c1c;--bad-bg:#fef2f2}
@media (prefers-color-scheme:dark){:root{--bg:#0f1115;--card:#171a21;--ink:#e5e7eb;--muted:#9ca3af;--line:#2a2f3a;--accent:#e0534a;--ok:#34d399;--ok-bg:#0c2a21;--warn:#fbbf24;--warn-bg:#2b210a;--bad:#f87171;--bad-bg:#2d1315}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,"Segoe UI",sans-serif}
header{background:var(--card);border-bottom:1px solid var(--line)}
header div{max-width:68rem;margin:0 auto;padding:.9rem 1.25rem;display:flex;align-items:center;gap:.75rem;flex-wrap:wrap}
.logo{width:2rem;height:2rem;border-radius:.5rem;background:var(--accent);color:#fff;display:grid;place-items:center;font-weight:700}
header h1{font-size:1.1rem;margin:0}header p{margin:0;color:var(--muted);font-size:.85rem}
nav{margin-left:auto;display:flex;gap:1rem}a{color:var(--accent);text-decoration:none}
main{max-width:68rem;margin:0 auto;padding:1.25rem}
h2{font-size:.8rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:1.5rem 0 .6rem}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));gap:.75rem}
.stat,.card{background:var(--card);border:1px solid var(--line);border-radius:.75rem;padding:1rem}
.stat b{display:block;font-size:1.7rem;line-height:1.2}.stat span{color:var(--muted);font-size:.85rem}
.card{margin-bottom:.75rem}.row{display:flex;gap:.75rem;align-items:center;flex-wrap:wrap}
.badge{font-size:.75rem;font-weight:600;border-radius:99px;padding:.15rem .6rem;background:var(--line)}
.ok{color:var(--ok);background:var(--ok-bg)}.warn{color:var(--warn);background:var(--warn-bg)}.bad{color:var(--bad);background:var(--bad-bg)}
.note{border-radius:.5rem;padding:.45rem .75rem;margin:.5rem 0;font-size:.9rem}
.muted{color:var(--muted)}.right{margin-left:auto}
input,select,button{font:inherit;color:inherit}
input,select{background:var(--card);border:1px solid var(--line);border-radius:.5rem;padding:.45rem .65rem}
button{background:var(--accent);color:#fff;border:0;border-radius:.5rem;padding:.5rem 1rem;font-weight:600;cursor:pointer}
button.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
table{width:100%;border-collapse:collapse;font-size:.9rem}th,td{text-align:left;padding:.45rem .5rem;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-weight:600}code,pre{font:.85rem/1.5 Consolas,monospace}pre{background:var(--bg);border-radius:.5rem;padding:.75rem;overflow:auto;margin:.5rem 0}
.empty{text-align:center;color:var(--muted);padding:2rem}

.hero{background:radial-gradient(120% 140% at 85% 20%,color-mix(in srgb,var(--accent) 45%,#0b1020),#0b1020 70%);
color:#fff;border-radius:1rem;padding:1.5rem 2rem;display:flex;gap:1.5rem;align-items:center;justify-content:space-between;
margin-bottom:1.25rem;overflow:hidden;flex-wrap:wrap}
.hero h3{font-size:1.7rem;line-height:1.25;margin:0 0 .8rem;max-width:24rem}
.hero .badge{background:rgba(255,255,255,.14);color:#fff;margin-right:.35rem;display:inline-block;margin-bottom:.35rem}
.pal{margin:0;text-align:center;font:600 12px system-ui;position:relative}
.pal span{display:inline-block;background:#fff;color:#111827;border-radius:12px 12px 12px 2px;padding:5px 11px;margin-bottom:2px}
.pal svg{display:block;width:9.5rem;height:auto;margin:0 auto}.words{flex:1;min-width:14rem}
.scene{width:17rem;height:12.5rem;perspective:700px;position:relative;margin:0 auto}
.world{position:absolute;left:50%;top:50%;width:0;height:0;transform-style:preserve-3d;
animation:spin 16s linear infinite;animation-delay:var(--t,0s)}
.world>*{position:absolute;left:0;top:0;transform-style:preserve-3d}
@keyframes spin{from{transform:rotateX(-14deg) rotateY(0)}to{transform:rotateX(-14deg) rotateY(360deg)}}
@keyframes sway{0%,100%{transform:rotateX(8deg) rotateY(-34deg)}50%{transform:rotateX(-6deg) rotateY(34deg)}}
@keyframes sweep{0%,100%{translate:0 -62px}50%{translate:0 62px}}
@keyframes pulse{50%{box-shadow:0 0 22px 8px rgba(248,113,113,.75)}}
@keyframes counter{from{transform:rotateY(0)}to{transform:rotateY(-360deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
@media (max-width:40rem){.hero{padding:1.25rem}.hero h3{font-size:1.3rem}}
.card{box-shadow:0 1px 2px rgba(0,0,0,.05),0 8px 24px -18px rgba(0,0,0,.35)}
.stat{transition:transform .2s}.stat:hover{transform:translateY(-3px)}
header img{width:2.4rem;height:2.4rem}

.link{height:2px;background:rgba(255,255,255,.45);transform-origin:0 50%}
.dot u{display:block;width:18px;height:18px;margin:-9px;border-radius:50%;background:radial-gradient(circle at 32% 30%,#fff,var(--accent));
animation:counter 16s linear infinite;animation-delay:var(--t,0s)}
.dot.hot u{background:radial-gradient(circle at 32% 30%,#fff,#ef4444);animation:counter 16s linear infinite,pulse 1.8s ease-in-out infinite}

:root{--bg:#1b1012;--card:#27181b;--ink:#f3e6dc;--muted:#b3978f;--line:#4a2f33;--accent:#e0534a;--ok:#9ccc65;--ok-bg:#22280f;--warn:#e9b44c;--warn-bg:#33270f;--bad:#ff8a7a;--bad-bg:#3d1613}
body{font-family:'Palatino Linotype','Book Antiqua',Palatino,serif;background-image:radial-gradient(rgba(255,220,190,.07) 1px,transparent 1.5px);background-size:9px 9px}
header{background:#120a0b;border-bottom:2px solid var(--accent)}header h1{font-size:1.45rem;letter-spacing:.02em}
.hero{background:#f0e4cc;color:#2c1b17;border-radius:2px;transform:rotate(-.5deg);box-shadow:0 14px 30px -12px #000}
.hero h3{font-size:1.9rem}.hero .badge{background:#2c1b17;color:#f0e4cc;border-radius:2px}.pal span{background:var(--accent);color:#fff}
.scene .link{background:#b3261e}
.stat{background:#f6e27a;color:#2c1b17;border:0;border-radius:2px;transform:rotate(-1.6deg);box-shadow:0 10px 18px -10px #000}
.stat:nth-child(even){background:#f3c6a5;transform:rotate(1.4deg)}.stat span{color:#5a4038}.stat.bad b{color:#8f1d16}
.card{border-radius:2px;position:relative;margin-top:1.4rem}
.card::before{content:'';position:absolute;top:-9px;left:50%;width:18px;height:18px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff9a8f,#a81f18);box-shadow:0 3px 5px #000}
"""


def frame(body: str, nav: str = "", head: str = "", extra_css: str = "") -> str:
    """`body`, `nav` and `head` are HTML: callers escape anything that did not come from this code."""
    phase = f"--t:-{time.time() % 1584:.2f}s"  # keeps animations in step when a page reloads itself
    return (
        "<!doctype html><html lang=en><head><meta charset=utf-8>"
        "<meta name=viewport content='width=device-width,initial-scale=1'>"
        f"<title>ProvHunter</title><link rel=icon href=\"{FAVICON}\">{head}<style>{CSS}{extra_css}</style></head>"
        f"<body style='{phase}'><header><div>{SMALL}"
        "<section><h1>ProvHunter</h1><p>Intrusion detection on provenance graphs</p></section>"
        f"<nav>{nav}</nav></div></header><main>{HERO}{body}</main></body></html>"
    )


def stat(value: object, label: str, tone: str = "") -> str:
    return f"<div class='stat {tone}'><b>{value}</b><span>{label}</span></div>"
