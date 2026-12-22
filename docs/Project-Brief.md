# Project Brief — Meat Price Explorer

IntelliDec LLC | Written 2026-12-22, after the fact: the project started 2026-10-26, before this
standard asked for a brief. Its original scope and questions are in the README and in
`MILESTONES.md` (Milestone 0); this brief restates them in the standard's shape and doesn't
change them.

**Kind:** a project (learning and portfolio work), not a business: no brand and no customers.

## 1. Purpose

Retail beef, pork and chicken prices rose sharply after 2015, and people blame many different
things: plant fires, meatpackers, bird-flu culls, inflation. This project answers one question
with free government data: **why do these meats cost what they do now, and is it justified?**
It shows what rose and what didn't after inflation, tests which news events really moved prices,
measures the cattle-shortage chain behind beef, and works out who gets each retail dollar.

## 2. Audience

| Who | What they need | How they find it |
|---|---|---|
| Employers reviewing the owner's work | Evidence of end-to-end data work: sourcing, cleaning, testing, honest statistics, clear writing, automation, a finished product | The portfolio page at schirko.com/scott, the GitHub repo, the presentation |
| A curious non-specialist | A plain-language answer to "why is meat so expensive?" | The project site's front page, findings guide and explorer |
| The owner | A project to learn and practise data science, GIS-adjacent supply-chain analysis and Python | — |

The site is kept out of search engines (noindex), so visitors arrive through the portfolio or a
shared link.

## 3. Goals and how we'll measure them

| Goal | Measure | Status (2026-12-22) |
|---|---|---|
| Answer the question with evidence a reader can check | Every number traceable to a notebook and a public source; a verdict with its tests defined first (D38) | Met (Milestone 4) |
| Be readable by a smart reader with little analytical training | Plain-language findings guide and reading guides in the notebooks (D42) | Met |
| Show professional practice | Automated tests, one-command refresh with safety checks, documented decisions (D1–D45) | Met (24, now 25 tests) |
| Stay current | Refreshed within about a week of each month's government release | Met for October and November 2026 |
| Be presentable to employers | Live project site, interactive explorer, 14-slide presentation with downloads | Met (Milestones 7–8) |

After first use (2026-11-15): at 3 months, monthly refreshes kept up with no missed month; at
6 months, the refresh routine documented well enough to run without help (Training-Guide.md);
at 12 months, a full year of new data folded in, with the verdict re-checked.

## 4. Competitors and alternatives

| Alternative | What it offers | What this project does differently |
|---|---|---|
| USDA ERS Meat Price Spreads pages | The official spreads data and short summaries | Combines spreads with prices, inflation, herd, slaughter and drought, and tests causes |
| BLS and FRED price series | The raw monthly prices | Explains them, adjusts for inflation, and checks events against ordinary months |
| News coverage of beef prices | Timely stories, often one cause at a time | Tests the popular claims with data and gives one consistent verdict |
| Industry analysis (CoBank, university extension) | Expert market outlooks | Shows every step in open notebooks, so anyone can check or rerun it |

## 5. Scope

**In:** U.S. national retail prices of ground beef, pork chops and chicken breast, 2015 on (some
supply data from 2010); inflation adjustment; 16 dated events; the drought → herd → price chain
for beef; price spreads (rancher, packer, store); a verdict; a static site, interactive explorer,
notebooks, presentation; a monthly refresh.

**Out:** regional or store-level prices; other cuts and products; forecasts of future prices;
investment or purchasing advice; user accounts, comments or any collection of visitor data; a
paid or branded service; a live server app (the explorer is static, D39).

## 6. Constraints

- **Free data and tools only:** BLS, USDA ERS, USDA NASS and the U.S. Drought Monitor (free API
  keys for BLS and NASS).
- **Hosting:** a folder inside the portfolio site on the company server (D36); this project writes
  only its own folder and screenshot (D41).
- **Privacy:** no visitor data collected; not indexed by search engines.
- **Runs on the owner's PC:** the refresh, notebooks and site build run locally (Python 3.14).

## 7. Assumptions and dependencies

- The government data sources stay free and keep their formats; when they change, the refresh
  stops safely before publishing (D31, D44).
- The portfolio project keeps serving `scott/meat-prices/` and owns the domain, server, TLS and
  headers.
- Owner: runs the monthly refresh, notebooks and presentation export, and pushes both repos.

## 8. Brand

None. A portfolio project shown on the owner's employer portfolio; it sits under IntelliDec LLC
only as one of the owner's projects on IntelliDec Desk.
