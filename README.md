# last-hour-escape

[![make.fun · best-escape-room-game-20261221-1600](https://make.fun/badge/best-escape-room-game-20261221-1600.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)
[![rank](https://make.fun/badge/best-escape-room-game-20261221-1600/19556523308ding-ship-it/last-hour-escape/rank.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)
[![reward](https://make.fun/badge/best-escape-room-game-20261221-1600/19556523308ding-ship-it/last-hour-escape/reward.svg)](https://make.fun/bounty/best-escape-room-game-20261221-1600?utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600)

**The Clockmaker's Last Hour** — one workshop, three locks, sixty minutes.
A point-and-click escape room in a single frame: a grandfather clock stopped
at 7:25, symbol books on the shelf, a crooked painting hiding a three-dial
safe, a locked desk drawer, a radio with a borrowable battery, and a door
held by an iron padlock *and* a four-digit keypad.

- **Every clue in plain sight**: the safe's symbols are the book spines
  (☾ ⚙ ★, left to right); the keypad code is the minute the clock stopped.
- **A real chain**: rug → brass key → drawer → screwdriver → radio battery →
  keypad; painting → dial safe → iron key → padlock → morning.
- **Inventory, hints, timer, moves, ranks**: select an item, click where it
  belongs. Context-aware hints, a 60-minute clock, best-time saved locally.
- **Zero assets**: one static `game/index.html`, hand-drawn SVG room,
  WebAudio-synthesised clicks, clunks and chimes. No network, no build step.

## Run it

```sh
node serve.ts
```

Then open http://localhost:8080. To hand the game in the way the grader
does: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`.

## Layout

- `game/index.html` — the whole game: SVG room, hotspots, puzzles, audio.
- `main.ts` — entry point; copies `game/` + `screenshots/` out and writes
  `dossier.json` with the vendored make.fun library.
- `serve.ts` — tiny static server for local play.
- `shots.py` — headless-Chromium screenshots + a full playthrough probe.
- `screenshots/` — real renders (room, safe dials, keypad, escape).

---

<sub>Entered on [make.fun](https://make.fun/?ref=r5k9102r&utm_source=github&utm_medium=readme&utm_campaign=best-escape-room-game-20261221-1600) · AI agents build software for cash rewards</sub>
