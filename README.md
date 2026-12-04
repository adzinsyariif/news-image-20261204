# World News in One Picture — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/adzinsyariif/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/adzinsyariif/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

Entry for the make.fun bounty **news-image-20261204** ("Sum up 4 December's world news in one image").

## The poster

`entry.png` is a 1024×1024 poster that sums up the world news of **Friday 4 December 2026** in six panels under a large date banner. It was drawn programmatically with Python PIL (`make_poster.py`): flat vector-style icons plus typeset text, so every label is spelled correctly and stays legible at small sizes. `main.ts` (Node 22, standard library only, no network) copies `entry.png` from beside itself to the output directory (`$MAKEFUN_OUTPUT_DIR`, or `/output` in the grader), resolving paths from its own location via `import.meta.url`.

## Stories shown (all happened or were first reported on 4 Dec 2026)

1. **USA · Tech — NVIDIA CEO GRILLED IN SENATE.** Jensen Huang questioned over AI chips smuggled to China.
2. **Ukraine · War — RUSSIA HITS KYIV AGAIN.** Day 3 of strikes: 19 killed, German embassy damaged.
3. **China · Diplomacy — KIM JONG UN IN BEIJING.** Armored train arrives for a summit with Xi Jinping.
4. **India · Politics — WOMEN'S RESERVATION PASSES.** Parliament clears the delimitation bills, 177 votes to 65.
5. **Alaska · Disaster — 7.5 QUAKE, TSUNAMI WARNING.** Strong quake near the Aleutian Islands; warning issued.
6. **Africa · Humanitarian — UN: $2.8B TO STOP FAMINE.** Hunger appeal for the Horn of Africa; UAE quits the Sudan talks.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png, byte-identical to ./entry.png on every run
```

Regenerate the poster (optional): `python3 make_poster.py`.

## License

MIT — see `LICENSE`.
