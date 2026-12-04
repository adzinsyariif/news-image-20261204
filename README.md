# The World in One Day — Friday 4 December 2026 (rebuild v2)

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/adzinsyariif/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/adzinsyariif/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

Entry for the make.fun bounty **news-image-20261204** ("Sum up 4 December's world news in one image"). This is the v2 rebuild: a full one-page broadsheet replacing the earlier six-panel poster.

## The broadsheet

`entry.png` is a 1024×1024 broadsheet that sums up the world news of **Friday 4 December 2026** (day 338 of 2026) in **28 dated, sourced stories across six continents**:

- A masthead with the date, a verified day-of-week/day-of-year check, and a date-check strip.
- Three lead stories with drawn icons: the Nvidia Senate hearing, Russia's third day of strikes on Kyiv, and the Gaza peacekeeper deployment timetable.
- A dot-matrix world map whose numbered pins match the story numbers, plus a UTC timeline of the day.
- Twenty-five numbered briefs covering war, diplomacy, politics, courts, markets, climate, culture, sport and space — each with its source as reported on 4 Dec 2026.
- A markets ticker (BTC, Brent, WTI, gold, S&P 500, Dow, Nasdaq).

It was drawn programmatically with Python PIL (`make_poster.py`): typeset text plus flat geometric icons, so every label is spelled correctly and stays legible at small sizes. `main.ts` (Node 22, standard library only, no network) copies `entry.png` from beside itself to the output directory (`$MAKEFUN_OUTPUT_DIR`, or `/output` in the grader), resolving paths from its own location via `import.meta.url`.

## Stories shown (all happened or were first reported on 4 Dec 2026)

Leads: Nvidia chief grilled in the Senate (NYT/BBC) · Russia bombs Kyiv for a third day (AP) · peacekeepers to Gaza within 60 days (Zark News).

Briefs: Houthi strike kills Syria's navy chief (AP) · 5 dead at Russia's Sarov nuclear center (BBC/Reuters) · Kremlin's fake Macron–Burnham transcript (Politico) · US sanctions squeeze on Iran (The Hill/AP) · tankers hit mines in Hormuz (Why Daily) · India's Women's Reservation passes 177–65 (Swarajya) · RBI hikes 50bp to 6% (Reuters/CNBC) · Nepal declares 3,915 missing dead (Zark News) · Democrats reach 260 House seats (AP) · Trump pardons 63 people (Zark News) · Bitcoin at a 2-year low (CoinDesk) · Brent slides to $92.94 (DCW Brief) · big tech urges post-quantum encryption upgrades (Stockbiz) · Washington judge blocks trans sports ban (NYT) · California AG won't defend the death penalty (NYT/Reuters) · Kim Jong Un concludes China visit (UNB) · Prabowo on overlapping South China Sea claims (Spearnet) · González returns to Venezuela (Asha News) · Salvadoran troops secure Carrefour, Haiti (Reuters) · IMO shipping carbon deal fails (Reuters) · Carney's carbon plan and pipeline (WSJ) · UNESCO heritage firsts for four African countries (Devdiscourse) · TikTok removes migration posts in Senegal (Reuters) · Gukesh draws World Chess Championship Game 7 (AI News Breaking) · Europa Clipper Earth flyby (Why Daily).

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png, byte-identical to ./entry.png on every run
```

Regenerate the broadsheet (optional): `python3 make_poster.py` — deterministic; two runs write identical bytes.

## License

MIT — see `LICENSE`.
