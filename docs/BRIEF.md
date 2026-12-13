# GitHub Profile README: the boot log

Rewritten on 2026-12-13, when the project changed direction. The first brief (a project web
and links table, "a minimalist portfolio") is in git history.

## Summary

The profile page https://github.com/ntfifwyb shows one image: a systemd-style boot log that
never ends. Each line is one of the user's projects; it loops forever. It is not a portfolio:
the user now has a portfolio website.

## Style

Matches the user's repos: lightweight, monochrome, terminal-like, true black, small, fast.

- Pure black background in both GitHub themes; greys only; the viewer's monospace font.
- One animated SVG, a few KB, CSS only (no JavaScript, no external fonts or requests).
- About 8 lines visible; the log scrolls up a line at a time and loops without a seam.
- Motion stops for viewers who ask for reduced motion.

## Content

- `Welcome to ntfifwyb!`, then per group: `[  OK  ] Started <project>.service.` for each
  project and `[  OK  ] Reached target <group>.target.`
- Groups with no project yet: `[ WAIT ] Starting <group>.target...`
- Ends with the contact line as units: `Listening on email.socket.`,
  `Listening on linkedin.socket.`, `Reached target portfolio.target.`
- Names only, private projects included; nothing links (it is an image).

## Not doing

- A project list with links, descriptions, or a portfolio.
- Widgets, GitHub Actions or automated updates: the list is edited by hand.

## Constraints

- Development costs $0.
- Anthropic's rules: no Anthropic logos or implied endorsement; built from the user's own repos.
