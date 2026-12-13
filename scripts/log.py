#!/usr/bin/env python3
"""Draw the boot log (docs/boot.svg): an endless systemd-style boot, one line per project.

Each group is a target, each project a service started before it, and a group with no
projects yet is still starting. The log is drawn twice, one under the other, and scrolls up a
line at a time; when the first copy has gone by, the animation restarts on the identical
view, so the loop has no visible seam.

The list below is the only source: edit it, then run `python3 scripts/log.py`.
Projects are names only (private ones too); the SVG is an image, so nothing in it links.
"""
from pathlib import Path

GROUPS = {
    "Entrepreneurship": ["fiona", "portico"],
    "Bureaucracy": ["diplomatic-vat-refund", "relationship-evidence-toolkit", "university-hunt"],
    "Tools": ["lix", "claude-toolkit", "deep-uninstall-engine", "format-to-format",
              "local-engine-for-notes-and-search", "networked-encrypted-storage-terminal",
              "open-safe", "personal-linux-setup", "project-backlog", "screen-lighting-control",
              "torrent-getter", "voice-home-control"],
    "Anki": ["anki-setup", "deutsch", "english", "espanol", "esperanto", "mathematics", "ink",
             "psittacus"],
    "Games": ["karai-pyhare", "godot-game-template", "ps2-kit",
              "van-buren-van-buren-and-van-buren"],
    "Pedagogy": ["adaptive-instructional-method", "freeCodeCamp", "higher-dimensions",
                 "quantum-zeno-effect"],
    "Optimization": ["nfsh", "swjkja", "inpdcmprssr"],
    "Machine Learning": ["notebooks"],
    "Cybersecurity": [],
    "Mathematics": [],
}
CONTACT = ["Listening on email.socket.", "Listening on linkedin.socket.",
           "Reached target portfolio.target."]

ROWS = 8  # lines visible at once
LH = 18  # line height
BASE = 14  # baseline within a line: glyphs stay inside their own 18px row, so the clip never cuts a neighbour
SIZE = 13  # font size
CHAR = 0.6 * SIZE  # width of a monospace character
PAD = 12
STEP = 0.4  # seconds per line


def unit(name):
    return name.lower().replace(" ", "-")


def lines():
    """(status, text) per line; status None is a plain line."""
    out = [(None, "Welcome to ntfifwyb!")]
    for group, projects in GROUPS.items():
        out += [("  OK  ", f"Started {p}.service.") for p in projects]
        out.append(("  OK  ", f"Reached target {unit(group)}.target.") if projects
                   else (" WAIT ", f"Starting {unit(group)}.target..."))
    return out + [("  OK  ", c) for c in CONTACT]


def row(status, text):
    if status is None:
        return text
    return f'[<tspan{"" if status.strip() == "OK" else " class=\"w\""}>{status}</tspan>] {text}'


def draw():
    log = lines()
    n = len(log)
    w = round(PAD * 2 + CHAR * max(len(t) + 9 for _, t in log))
    h = PAD * 2 + LH * ROWS
    body = "".join(f'<text y="{i * LH + BASE}">{row(s, t)}</text>' for i, (s, t) in enumerate(log))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" xml:space="preserve" role="img" aria-label="A boot log that never ends: one line per project" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="{SIZE}">
<style>text{{fill:#8b8b8b}}tspan{{fill:#f0f0f0;font-weight:700}}tspan.w{{fill:#5a5a5a;font-weight:700}}#l{{animation:s {n * STEP:g}s steps({n}) infinite}}@keyframes s{{to{{transform:translateY(-{n * LH}px)}}}}@media (prefers-reduced-motion:reduce){{#l{{animation:none}}}}</style>
<rect width="100%" height="100%" fill="#000"/>
<clipPath id="v"><rect width="{w}" height="{ROWS * LH}"/></clipPath>
<g transform="translate({PAD} {PAD})" clip-path="url(#v)"><g id="l"><g id="c">{body}</g><use href="#c" y="{n * LH}"/></g></g>
</svg>
"""


def main():
    (Path(__file__).resolve().parent.parent / "docs/boot.svg").write_text(draw())


if __name__ == "__main__":
    main()
