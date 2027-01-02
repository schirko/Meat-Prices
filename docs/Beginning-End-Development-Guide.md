# Beginning-to-End Development Guide — Meat Price Explorer

The main record of the project: every phase, what was built, why, and how it was checked,
plus the change log. Item-by-item detail is in the progress log of `MILESTONES.md`;
the reasoning is in `DECISIONS.md`.

## Overview

Meat Price Explorer explains why U.S. beef, pork and chicken cost what they do now, using free
government data (Project-Brief.md).

- **Folder:** `B:\Development\Python\Meat-Prices` on the owner's PC
- **Code:** GitHub, `schirko/Meat-Prices` (public)
- **Live:** https://schirko.com/scott/meat-prices/ (static pages inside the portfolio, built into
  `B:\Development\Python\Schirko\scott\meat-prices\`)
- **Other documents:** Project-Brief.md, Site-Milestones.md, Enhancements-and-Bugs.md,
  Learning-Guide.md, Training-Guide.md, Users-Manual.md, Fallback-Guide.md, Disaster-Recovery.md,
  Security.md, Pre-Launch-Checklist.md, Technical-Design.md; plus the project's own FINDINGS.md, DECISIONS.md,
  MILESTONES.md, DATA_SOURCES.md, DATA_DICTIONARY.md and PRESENTATION_PLAN.md

## Tech stack and outside services

| Part | What | Notes |
|---|---|---|
| Language | Python 3.14 on the owner's PC; 3.12 in GitHub Actions | Packages in `requirements.txt` (not yet pinned: Enhancements #9) |
| Analysis | pandas, statsmodels, matplotlib, Jupyter (run in PyCharm) | Notebooks 01–13 in `notebooks\` |
| Site build | `src/build_site.py`: nbconvert, mistune, string templates; PyMuPDF for slide images | Static HTML, no server code |
| Tests | pytest (25 tests), GitHub Actions on every push | `tests\` |
| Hosting | schirko.com's Coolify app on the company VPS (OVHcloud) | Owned by the Schirko project; server in Shared-Infrastructure-Recovery.md |
| BLS Public Data API | Retail prices and CPI | Free key (`BLS_API_KEY` in `.env`); version 2 allows 500 requests a day |
| USDA NASS Quick Stats API | Cattle herd and slaughter | Free key (`NASS_API_KEY` in `.env`); 50,000 rows per request |
| USDA ERS Meat Price Spreads | Rancher, packer and store shares | Public CSV files, no key |
| U.S. Drought Monitor | Drought in cattle country | Public web service, no key |
| Claude Slides | The presentation deck | In the owner's Claude account; exports in `presentation\` |
| Local AI models | None used | — |

## Decisions

The full record, with every option and reason, is `DECISIONS.md` (D1–D45). The choices that shape
the project most:

| Date | Decision | Options considered | Why | Revisit if |
|---|---|---|---|---|
| 2026-10-26 | Free official data only (D4) | Paid data feeds | Anyone can check every number | A needed series is only available paid |
| 2026-10-26 | Show prices at the time and after inflation (D5, D27) | Only one view | Separates "meat got dearer" from "everything did" | — |
| 2026-11-13 | One-command refresh that publishes only if checks pass (D31) | Re-run notebooks by hand | Safe, repeatable monthly updates | A source changes format often |
| 2026-11-14 | Test events against ordinary months (D34) | Model intervals alone | The first method flagged about 30% of ordinary months | — |
| 2026-11-15 | Measure the supply chain one link at a time (D37) | One combined model | Each step can be checked on its own | More years of data allow monthly models |
| 2026-11-15 | Define "justified" before judging (D38) | A judgement call | The verdict can't drift with the numbers | — |
| 2026-11-15 | Static site inside the portfolio, not Streamlit (D36, D39) | Streamlit app, GitHub Pages | No server to run; hidden from search engines | The explorer needs live queries |
| 2026-11-16 | This project writes only its own folder (D41) | Editing the portfolio card | Clear ownership between projects | — |
| 2026-11-19 | Tell the story as a presentation with downloads (D43) | Notebooks only | Business readers want a story | — |
| 2026-11-24 | Keep months that roll off USDA's recent files (D44) | Wait for USDA's history file | The refresh would stop for months | USDA changes its file layout |
| 2026-12-19 | Milestone progress on the front page (D45) | — | Asked for by the portfolio project | — |

## Phase 0: Setup (2026-10-26)

- **Built:** scope and questions (README), a mockup of the main page, folder structure,
  docs, `.gitignore`, `requirements.txt`.
- **Why:** a portfolio project that answers one clear question with free data (D1–D4).
- **Checked:** folder layout matches the README; `.env` ignored by git.

## Phase 1: Get the data (2026-10-26)

- **Built:** notebooks 01–05: BLS retail prices and CPI, USDA ERS price spreads, USDA NASS
  herd and slaughter, Drought Monitor weighted by where the cows are, grocery categories.
- **Checked:** series IDs against the agencies' own pages; overlaps between files compared
  before combining (D21); problems found and recorded (thousands commas, a mislabeled
  USDA column, D23).

## Phase 2: Clean and explore (2026-10-26)

- **Built:** notebook 06 (`master_monthly.csv`, the column dictionary), notebook 07 (charts).
- **Checked:** one row per month, no unexpected gaps, shares add up to 100%.

## Phase 3: Event timeline (2026-11-14)

- **Built:** 16 dated, sourced events (`data/processed/events.csv`), notebook 08.
- **Checked:** every event has a source link; popular claims included on purpose (D28, D33).

## Phase 4: Analysis and verdict (2026-11-14 to 11-15)

- **Built:** notebook 11 (event tests), 12 (supply chain), 13 (verdict).
- **Checked:** event tests calibrated against ordinary months (D34); supply-chain fits with
  robust errors and out-of-sample checks (D37); the verdict's three tests defined first (D38).

## Phase 5: Interactive explorer (2026-11-15)

- **Built:** `explore.html`, a static page (D39).
- **Checked:** every view opened and compared with the notebooks' numbers.

## Phase 6: Automate and test (2026-11-13)

- **Built:** `src/` pipeline, one-command refresh, 23 tests (now 24), GitHub Actions.
- **Checked:** the pipeline reproduces every processed file exactly (D31).

## Phase 7: Publish (2026-11-15 to 11-20)

- **Built:** the project site at schirko.com/scott/meat-prices (D36), the shared portfolio
  bar (D40), plain-language guides (D42), the 14-slide presentation with downloads (D43).
- **Checked:** live pages, noindex on every page, the back bar, all downloads.

## Since launch

Monthly refreshes, fixes and requests are in the change log below.

## Change log

| Date | Change | How it was checked | Ref |
|---|---|---|---|
| 2026-11-19 | Project folder moved to `B:\Development\Python` | Paths updated; tests pass | MILESTONES log |
| 2026-11-20 | Presentation downloads live (PDF, PowerPoint, web page, slide images) | Live page checked | D43 |
| 2026-11-24 | Refresh stopped: USDA "recent" file dropped April chicken. Fixed to keep earlier downloads | Rebuilt from real downloads: only October added, nothing lost; new test | D44 |
| 2026-11-26 | October 2026 data refresh; write-ups and deck updated | Numbers checked against notebook output | MILESTONES log |
| 2026-11-30 | Build empties the site's presentation folder first; makes the web version when there's no HTML export | Tested with the real PDF; live page checked | D43 |
| 2026-12-11 | GitHub repo renamed to `Meat-Prices`; links updated | GitHub API confirmed the name; pushed commit checked | MILESTONES log |
| 2026-12-18 | November 2026 data refresh (data) | All checks and 24 tests passed; no revisions | MILESTONES log |
| 2026-12-19 | Milestone line, Milestones section and notebooks index link on the front page | Rendered and checked; built page verified | D45 |
| 2026-12-19 | Project documents added: Training Guide, User's Manual, Learning Guide, this guide, Enhancements and Bugs, Fallback Guide, Disaster Recovery, Security, Pre-Launch Checklist, credits | Read through against the code and docs | — |
| 2026-12-19 | November write-ups: README, findings guide, deck (new charts and numbers); notebook 07 privacy fix | Each number checked against notebooks 12–13 and the master table; notebooks searched for the user folder | Enhancements #3, #5 |
| 2026-12-22 | Security review against the IntelliDec security checklist v3: all 53 items recorded in Security.md (7 Done, 4 Partly, 3 Not yet, 23 Doesn't apply, 16 Shared); Secrets, Privacy and legal, Incident plan and before-push sections added; NASS errors no longer repeat the address that holds the key | Full git history pattern-scanned (no secrets); code searched for shell calls and string-built queries; explorer input handling read; 25 tests pass on a fresh clone, including the new security test | Security.md; Enhancements #9–14 |
| 2026-12-22 | Project-Brief.md written (after the fact, restating the original scope in the standard's shape); Docs standard line added as "11 (partial)" | Brief checked against the README, MILESTONES.md and the decisions it cites | Enhancements #15, #16 |
| 2026-12-23 | Desk letters: Security.md given the "Hosted by schirko.com" line and the corrected two-part history scan (no matches); rule 13 applied (roles, not names, in every document, the README and code comments); Disaster-Recovery links to Shared-Infrastructure-Recovery.md and gains Emergency plan and Restore tests; Upkeep, Rules for working on this project, an owner section in the Users Manual; Overview, Tech stack and Decisions here; task list given a Closed column and priority meanings; Instructions 15 and Docs standard 11 recorded | Searched every document for names; history scan re-run on all 55 commits; documents read through after editing | Desk letters of 2026-12-22 and 2026-12-23 |
| 2026-12-28 | Technical-Design.md written from the Desk template (v4): architecture diagram, data model, interfaces, 17 business rules with their tests (12 tested; the rest are Enhancements #17), key decisions, quality, known gaps. Instructions 17 and Docs standard 14 (partial, #19) recorded; coding baseline adoption filed (#18); two "Desk:" suggestions (#20, #21); the last name in a code comment (`tests/test_master.py`) changed to "the owner" | Every rule, test, file and command checked against the code; test count from the test files (25) | Desk letters of 2026-12-25, 2026-12-26 and 2026-12-28 |
| 2026-12-29 | Coding baseline files added (`.pre-commit-config.yaml`, `baseline/` scripts, `pyproject.toml` with the Ruff rules, `requirements-dev.txt`), copied exactly from IntelliDec Desk's Coding-Baseline.md. One project rule added: `src/**` may use print, because those modules are the project's commands. `requirements.txt` and `requirements-test.txt` pinned to the owner's .venv versions (closes #9). pip-audit: one finding, pillow (#22). Previewed the Ruff and notebook checks on a fresh clone: 42 findings (#23); notebooks 01–03 not run in order (#24) | Config files parsed; pinned versions installed and 25 tests passed in Claude's workspace; pip-audit run on the pinned list | Enhancements #9, #18, #22–25 |
| 2026-12-29 | Coding baseline switched on: gitleaks installed, hooks installed, `pre-commit run --all-files` run once. Ruff reformatted 25 files (all 11 notebooks, the `src` modules and tests) and fixed 16 findings (import order, 3 unused imports, `range(0, n)` → `range(n)`, one f-string with no values); 27 left (#23); gitleaks found no secrets. The formatting went in on its own commit with `SKIP=ruff-check,notebooks-ran`, because those two checks still fail on old code and old notebooks (#23, #24, #25) | Compared every file before and after: Python code identical in meaning except the fixes listed; notebook outputs, execution counts and Markdown unchanged; no comment lost; 25 tests pass on the reformatted code | Enhancements #18, #23–25 |
| 2026-12-29 | Push stopped by the hooks: the Desk's `.pre-commit-config.yaml` ran the commit checks at push time too (no `stages`), and old Ruff findings and notebooks 01–03 failed again. Fixed by adding `default_stages: [pre-commit]`, so a push runs only the tests; reported to the Desk (#26) | Push re-run: only the test hook ran, and it passed | Enhancements #26 |
| 2026-12-29 | Presentation downloads re-exported with November 2026 data (PDF and PowerPoint from the deck; the build made the cover, slide images and web version); site rebuilt and pushed | Every headline number in the PDF checked against `master_monthly.csv` (beef $6.76, +62%, CPI +42%, +29% vs 2015–19, beef +14% / pork −23% / chicken −17% after inflation, 2026 beef $6.86); PowerPoint: 14 slides, same numbers; built front page: four download links point to existing files, "Data through November 2026" | D43; Meat-Prices 5d35d16, Schirko fec56bf |
| 2026-12-29 | Enhancements #17, first part: 9 tests for BR-11 (refresh publishes only when checks pass), BR-12 (drought weights) and BR-17 (front-page numbers from the data). The BR-17 test found stale typed numbers on the front page (86%, $1.11 → $0.30 instead of 84%, $1.10 → $0.35; Enhancements #27). Fixed: `readme_charts.beef_parts_by_stage` computes them with notebook 13's method and the build fills them in. Five analysis figures from notebooks 11–13 stay typed until BR-14 and BR-15 move into `src/`. 15 of 17 business rules now tested | 34 tests pass in Claude's workspace; the new figures equal notebook 13's saved table (84%, $1.10, $0.35); the changed sentence rendered and read; Ruff clean on the changed files | Enhancements #17, #27 |
| 2026-12-30 | Security checklist S46 and S53 finished (Enhancements #11, #12): Dependabot alerts turned on; listening-port check run with a PyCharm notebook open. This project's servers listen on this PC only. One program outside this project listened on the network and was reported to the owner (recorded with the PC, not here) | Owner confirmed the GitHub setting; owner ran the checklist's port command and pasted the output, read line by line | Security.md S46, S53 |
| 2026-12-30 | The program found listening on the network during the S53 check was identified by the owner as IntelliDec Desk's own app. Reported to the Desk as a "Desk:" item (#28), since the Desk project owns it | Owner looked up the program from its process ID | Enhancements #28 |
| 2027-01-01 | Adopted instructions v18 and Docs standard v15 (partial, #19): `pyproject.toml` target-version set to the oldest Python the code runs on (3.12, the version GitHub Actions tests with; was 3.14); the monthly routine audits requirements-dev.txt too; Technical-Design.md brought to template v5 (section 6 names DECISIONS.md as the decision log); Disaster-Recovery.md links the Schirko project's runbook by path; Desk item #21 closed (v15 answers it); Desk items #29–31 filed. Helpers and local models may now be used without asking (v18); none used for this change. Not applicable here: server and Coolify rules, the GPU rule (no models), the holding-page set, a Study Map; claude-project-files\ has nothing to copy (this Claude project holds no files, checked 2027-01-01) | Ruff clean with py312 on every file it checks (same findings as before, #23); tests 34 passed; each edited document re-read | Desk letter 2026-12-31 (instructions v18); standard v15 |
