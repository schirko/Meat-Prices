# Beginning-to-End Development Guide — Meat Price Explorer

The main record of the project: every phase, what was built, why, and how it was checked,
plus the change log. Item-by-item detail is in the progress log of `MILESTONES.md`;
the reasoning is in `DECISIONS.md`.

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
