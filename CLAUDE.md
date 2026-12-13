# ntfifwyb

The user's GitHub profile README (https://github.com/ntfifwyb): an endless, monochrome
systemd-style boot log whose lines are the user's projects. Not a portfolio: that is the
separate portfolio website.

The spec is `docs/BRIEF.md`; decisions are in `docs/DECISIONS.md`.

The log (`docs/boot.svg`) is drawn by `scripts/log.py` from the project list in it: edit the
list, run `python3 scripts/log.py`, commit the output (`.local-ci` checks they match).
Style: true black, greys only, monospace, small (a few KB), no JavaScript.

The repo is public (since 2026-11-25): everything committed here is visible to anyone.

## Not doing

- A portfolio or project list with links (the portfolio website does that).
- Auto-generated widgets (stats cards, streaks, language charts, badges).
- Automated updates: the list is edited by hand.

## Constraints

- Development costs $0.
- Anthropic's rules (checked 2026-11-25, Usage Policy effective 2026-11-12): allowed, with
  limits: no Anthropic logos or implied endorsement; built from the user's own repos.
