# Learning Guide — Meat Price Explorer

A plain-language account of what was built, why it was built that way, and what a future
developer (or a new Claude session) needs to know to carry on with confidence. The full
reasoning behind each choice is in `DECISIONS.md` (D1–D45); this guide is the map.

## What it is, in one paragraph

A data project that explains U.S. beef, pork and chicken prices since 2015. It downloads
free government data, combines it into one monthly table, tests which news events really
moved prices, measures the chain drought → ranchers sell cows → smaller herd → higher
beef price, works out who gets each retail dollar, and reaches a verdict. It's published as
a static website (front page, interactive explorer, notebooks, docs, a presentation) inside
The owner's portfolio at schirko.com/scott/meat-prices.

## How the pieces fit

```
government data ──> src/refresh.py ──> data/processed/master_monthly.csv
                      (download, build in a temp folder, check, publish only if checks pass)
master table ──> notebooks 07–13 (analysis, run by hand in PyCharm)
master table + notebooks + docs ──> src/build_site.py ──> Schirko/scott/meat-prices/ ──> Coolify ──> live site
master table ──> src/presentation_charts.py ──> deck charts ──> Claude Slides deck ──> exports in presentation/
```

## The decisions that shape everything

1. **Free, official data only** (D4). Anyone can check every number.
2. **Show prices both at the time and after inflation** (D5, D27). "Real" prices are in the
   latest month's dollars, so the numbers shift slightly every month.
3. **Test events against ordinary months, not by eye** (D6, D34). The first method would
   have called about a third of ordinary months "events"; comparing with ordinary months fixed it.
4. **Measure the supply chain one link at a time** (D37), with yearly data and honest
   uncertainty. The key number: a 1% smaller herd goes with about 1.8% higher real beef prices.
5. **"Justified" has a definition** (D38): inflation, who got the money, and whether supply
   explains the price.
6. **The app is a static page, not Streamlit** (D39). No server to run, nothing to break.
7. **Published inside the portfolio** (D36, D40, D41). The project writes only its own
   folder and screenshot; the portfolio page belongs to the portfolio project.
8. **Written for a smart reader with little analytical training** (D42).

## Things that will bite you if you don't know them

- **Refresh safety net.** The refresh only replaces data if every check passes. When it
  stops, that's the system working: read `REFRESH_REPORT.md` (example: D44).
- **USDA's "recent" files roll.** Each new month pushes the oldest off. The pipeline reads
  earlier downloads to keep those months (D44), so keep the old `data\raw\ers_*` folders.
- **The October 2025 gap.** No prices were collected during the shutdown; that month is
  filled from its neighbours (D18).
- **Presentation exports.** The deck's export menu gives PDF and PowerPoint (HTML isn't
  always offered). The build makes slide images and, if needed, the web version from the
  PDF, and empties the site's presentation folder first so old files can't linger (D43).
- **A moved folder breaks the venv.** Rebuild it (Training-Guide.md, section 2).
- **PyCharm can save an old copy over a newer doc.** Reload from disk before editing.
- **Windows ignores capital letters in folder names**: `meat-prices` and `Meat-Prices` are
  the same folder. The GitHub repo is `schirko/Meat-Prices` (renamed 2026-12-11).

## Where to look

| To find | Read |
|---|---|
| Why something was done | `DECISIONS.md` |
| What was done when, and how it was checked | `Beginning-End-Development-Guide.md`, `MILESTONES.md` progress log |
| How to run it | `Training-Guide.md` |
| What's left to do | `Enhancements-and-Bugs.md` |
| The findings in plain language | `FINDINGS.md` |
| Every data column | `DATA_DICTIONARY.md` |
| How the code is built, its business rules and their tests | `Technical-Design.md` |

## Rules for working on this project

One line each, with why. This is the one place these rules live.

1. Write only inside `scott\meat-prices\` and its screenshot in the Schirko folder; never `scott\index.html` (the portfolio project owns it, D41).
2. Never commit `.env` or put a key in a document, chat or error message (the keys are the only secrets, Security.md).
3. Never bypass the refresh's checks; a stop means something changed at a source (D31, D44).
4. Keep the old `data\raw\ers_*` download folders: the price-spread fix reads them (D44).
5. Delete the old presentation exports before re-exporting, or the build may pick an old file (D43).
6. Reload from disk in PyCharm before editing a document Claude changed (an older open copy has overwritten newer ones, Enhancements #8).
7. Refer to people by role in documents ("the owner"); the owner may be named only on the portfolio pages themselves (Project Docs Standard, rule 13).
8. Numbers in the write-ups come from the notebooks and the master table, never typed from memory (D38, D42).
9. The owner runs git; Claude gives the commands (instructions).
