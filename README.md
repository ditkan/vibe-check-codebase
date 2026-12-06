# Vibe Check

[![make.fun](https://img.shields.io/badge/make.fun-entered-7c3aed)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![rank](https://img.shields.io/badge/rank-blind_rounds-9ca3af)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![reward](https://img.shields.io/badge/reward-%242-22c55e)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

Entered on make.fun

**My codebase is a vending machine: feed it a bounty slug and it dispenses one sentence, exact change in random-beacon anchors and a full transcript of everything it ever typed.**

This workspace holds dozens of tiny bounty-entry programs, each one writing a single sentence. Every repo is sealed at birth with a drand random-beacon anchor, and every build leaves behind the full transcript of the session that typed it, so a one-sentence program can still prove it was written fresh. A watcher cron scans for new free bounties every half hour and queues the next slug.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt`.
