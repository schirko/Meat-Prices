# Technical Design: Meat Price Explorer

- **Last updated:** 2027-01-01
- **Matches code at:** `00e360c` (2026-12-29), plus the Enhancements #17 tests and front-page fix committed with this update
- **Template version:** 5

## 1. Overview

Meat Price Explorer explains why U.S. beef, pork and chicken prices rose after 2015, using free
government data (Project-Brief.md). It runs on the owner's PC: one command downloads the data from
four outside services, builds and checks a monthly table, and publishes it only if every check
passes. Notebooks analyse that table. A second command builds static pages (front page, explorer,
notebook pages, the presentation section) into the Schirko project's folder. schirko.com serves those
pages at https://schirko.com/scott/meat-prices/ after the Schirko repo is pushed. Nothing runs on a
server: the pages are plain files with no sign-in, no forms and no database.

## 2. Architecture

```mermaid
flowchart LR
    subgraph sources[Outside data services]
        bls[BLS API<br/>prices, CPI]
        ers[USDA ERS<br/>price-spread CSVs]
        nass[USDA NASS Quick Stats<br/>herd, slaughter]
        usdm[U.S. Drought Monitor]
    end
    subgraph pc[The owner's PC]
        refresh["python -m src.refresh<br/>download, build, check"]
        raw[(data/raw/<br/>not in git)]
        processed[(data/processed/<br/>master_monthly.csv, 6 more tables, events.csv)]
        nb[notebooks 01-13<br/>run in PyCharm]
        charts["src.readme_charts<br/>src.presentation_charts"]
        build["python -m src.build_site"]
        pres[presentation/<br/>PDF + PowerPoint exports]
    end
    deck[Claude Slides deck<br/>the presentation's master]
    site[(Schirko repo<br/>scott/meat-prices/)]
    live[schirko.com/scott/meat-prices/<br/>served by Coolify]

    bls & ers & nass & usdm --> refresh
    refresh --> raw --> refresh
    refresh -- only if every check passes --> processed
    processed --> nb
    processed --> charts
    processed --> build
    nb --> build
    deck -- owner exports --> pres --> build
    charts --> build
    build --> site -- owner pushes --> live
```

**How to read it:** data flows left to right. The refresh is the only step that talks to the outside
services. Everything after it reads the saved, checked files in `data/processed/`.
**What it means:** a bad download can't reach the site. The refresh stops before publishing, and the
pages always come from the last good table.

| Part | What it does | Where it lives in the code | Runs on |
|---|---|---|---|
| Settings | Paths, start years, series IDs, ranges, known gaps, service addresses | `src/config.py` | PC |
| BLS | Retail prices and CPI from the BLS API (key in the POST body) | `src/bls.py` | PC |
| ERS | Price-spread CSVs, merged with earlier downloads (D44) | `src/ers.py` | PC |
| NASS | Herd and slaughter from Quick Stats (key never shown in errors) | `src/nass.py` | PC |
| Drought | Weekly Drought Monitor stats, weighted by beef cows per state (D26) | `src/drought.py` | PC |
| Master table | Joins everything by month, fills short gaps, adds real prices, writes the data dictionary | `src/master.py` | PC |
| Checks | Every check the table must pass before it's published | `src/checks.py` | PC, GitHub Actions |
| Refresh | Downloads, builds into a temporary folder, checks, publishes or stops; writes `REFRESH_REPORT.md` | `src/refresh.py` | PC |
| Notebooks | Analysis: sources (01–05), cleaning (06), exploring (07), events (08, 11), supply chain (12), verdict (13) | `notebooks/` | PC (PyCharm) |
| Charts | README and presentation charts from the master table | `src/readme_charts.py`, `src/presentation_charts.py` | PC |
| Site build | Front page, explorer, notebook pages, docs pages, presentation section, milestone line | `src/build_site.py`, `src/site_template.html`, `src/explore_template.html` | PC |
| Presentation | The story deck. Its master is a Claude Slides artifact; the PDF and PowerPoint exports are kept in `presentation/` (D43) | `presentation/`, `src/build_site.py` (`presentation_html`) | Claude (deck), PC (build) |
| Tests | Data checks on the committed table, plus unit tests | `tests/` | PC, GitHub Actions |
| Scheduled refresh (not installed) | Script for a monthly job (Enhancements #1) | `deploy/monthly_refresh.sh` | — |

## 3. Data model

| Table or file | Key fields | Size | Holds personal data? | Where it lives | Backed up by |
|---|---|---|---|---|---|
| `data/raw/<source>_YYYYMMDD/` | Each service's download, as received | A few MB per month | No | PC only (not in git, D9) | Not backed up: re-downloaded on demand. The old `ers_*` folders are kept, because the ERS merge reads them (D44) |
| `data/processed/master_monthly.csv` | `date` (one row per month); 55 data columns: prices, real prices, ERS values and shares, herd, slaughter, drought, CPI categories, `filled_columns` | 203 rows (2010-01 to 2026-11) | No | git (GitHub) | GitHub; rebuilt by `python -m src.refresh --offline` |
| `data/processed/` (6 other CSVs from the refresh) | ERS spreads (long), NASS herd and slaughter, drought monthly and state weights, CPI grocery categories | Small | No | git | GitHub |
| `data/processed/events.csv` | One row per dated event (D28: dates, category, sources) | 16 events | No | git | GitHub |
| `docs/DATA_DICTIONARY.md` | Every master-table column with units, source and dates | 56 entries | No | git | Written by the refresh |
| `presentation/` | Exported deck (PDF, PowerPoint); the build makes the cover, slide images and web version | About 5 MB | No | git | GitHub; the master is the Claude Slides artifact |
| `.env` | `BLS_API_KEY`, `NASS_API_KEY`, `SITE_DIR` | 3 lines | No (keys are secrets) | PC only, git-ignored | Keys in the owner's password manager (Security.md) |

Disaster-Recovery.md has the rebuild steps.

## 4. Interfaces

| Interface | Kind | Sign-in needed | Purpose |
|---|---|---|---|
| `python -m src.refresh` | Command | No (API keys from `.env`) | Download, build, check, publish; `--offline` rebuilds from saved downloads; `--dry-run` builds and checks without publishing |
| `python -m src.build_site` | Command | No | Build every page into `SITE_DIR` |
| `python -m src.readme_charts` | Command | No | README charts into `docs/images/` |
| `python -m src.presentation_charts` | Command | No | Deck charts into `docs/presentation_charts/` |
| `pytest` | Command | No | Run all tests; GitHub Actions runs them on every push (`.github/workflows/tests.yml`) |
| BLS API v2 | Outside service | API key | Retail prices and CPI |
| USDA ERS price-spread files | Outside service | No | Farm, wholesale and retail values |
| USDA NASS Quick Stats API | Outside service | API key | Herd and slaughter |
| U.S. Drought Monitor data services | Outside service | No | Drought statistics |
| `/scott/meat-prices/` (front page) | Page | No | Findings, charts, milestone line, presentation downloads |
| `/scott/meat-prices/explore.html` | Page | No | Interactive explorer (data embedded in the page, no server calls) |
| `/scott/meat-prices/notebooks/` | Pages | No | Every notebook exported with its saved results |
| `/scott/meat-prices/docs/…` | Pages | No | Findings, decisions, data sources, data dictionary and plan (`MILESTONES.md`) as pages |

Every page carries a noindex tag, and schirko.com sends a noindex header (D36). No other project calls
this one, so there is no Interface Contract.

## 5. Business rules

| ID | Rule | Where in code | Test that proves it |
|---|---|---|---|
| BR-1 | A gap of up to 2 months with values on both sides is filled with the straight-line average; longer gaps and gaps at either end stay empty (D18) | `src/master.py:fill_short_gaps`, `config.MAX_FILL_GAP` | `test_single_gap_filled_with_neighbor_average`, `test_long_gap_left_empty`, `test_gap_at_end_not_filled` |
| BR-2 | Filled values are flagged in `filled_columns`, name real columns, and stay rare (at most 6 months) | `src/checks.py:check_filled` | `test_master_check[check_filled]`, `test_only_october_2025_filled` |
| BR-3 | Real price = price × (CPI in the latest month ÷ CPI in that month), so real equals nominal in the latest month (D5, D27) | `src/master.py:build`, `src/checks.py:check_real_prices` | `test_master_check[check_real_prices]` |
| BR-4 | ERS: wholesale-to-retail spread = retail − wholesale; farm, packer and store shares add to 100% (D22, D23) | `src/checks.py:check_ers_arithmetic` | `test_master_check[check_ers_arithmetic]`, `test_shares_not_adding_to_100_caught` |
| BR-5 | Every value sits in a sensible range for its unit, which catches cents read as dollars and percent columns holding cents | `src/checks.py:check_ranges`, `RANGES` | `test_master_check[check_ranges]`, `test_cents_read_as_dollars_caught`, `test_percent_stored_as_cents_caught` |
| BR-6 | Prices start in 2015 (D3); herd, slaughter and drought start in 2010 (D24) | `config.PRICE_START_YEAR`, `config.HERD_START_YEAR`, `checks.check_start_dates` | `test_master_check[check_start_dates]` |
| BR-7 | No month is missing, and only the gaps listed in `KNOWN_GAPS` are allowed | `checks.check_months`, `checks.check_gaps` | `test_master_check[check_months]`, `test_master_check[check_gaps]`, `test_missing_month_caught`, `test_unexpected_gap_caught`, `test_known_gap_allowed` |
| BR-8 | Every column is in the data dictionary, and the dictionary lists nothing extra | `checks.check_dictionary` | `test_every_column_documented`, `test_undocumented_column_caught` |
| BR-9 | ERS months that roll off the "recent" file are kept from earlier downloads; the newest download wins where they overlap (D44) | `src/ers.py:load_with_earlier` | `test_ers_keeps_months_that_rolled_off_the_recent_file` |
| BR-10 | ERS values with thousands commas are read as numbers | `src/ers.py:load_file` | `test_ers_values_with_thousands_comma` |
| BR-11 | The refresh publishes only when every check passes; otherwise the current files stay unchanged (D31) | `src/refresh.py:main` | `test_refresh_does_not_publish_when_a_check_fails`, `test_refresh_does_not_publish_when_the_build_fails`, `test_refresh_dry_run_does_not_publish`, `test_refresh_publishes_when_every_check_passes` |
| BR-12 | Drought is weighted by beef cows: the states holding 75% of U.S. beef cows in 2019, with fixed weights (D26) | `src/drought.py:state_weights`, `config.DROUGHT_*` | `test_drought_weights_keep_the_states_holding_75_percent_of_beef_cows`, `test_drought_weights_use_the_fixed_2019_weights_and_75_percent_target` |
| BR-13 | Events follow the D28 format: required fields, valid dates and categories, sources | `data/processed/events.csv` | `test_events_file` |
| BR-14 | An event "moved" a price only if its change beats ordinary months (D34) | `notebooks/11_event_tests.ipynb` | none yet (Enhancements #17) |
| BR-15 | The verdict uses the "justified" test defined before the numbers were read (D38) | `notebooks/13_verdict.ipynb` | none yet (Enhancements #17) |
| BR-16 | API keys never appear in error messages | `src/nass.py:get` | `test_nass_errors_never_show_the_api_key` |
| BR-17 | Numbers on the front page are filled from the master table at build time, not typed | `src/build_site.py:main`, `readme_charts.summary_numbers`, `readme_charts.beef_parts_by_stage` | `test_front_page_has_no_typed_numbers_beyond_the_known_list`, `test_front_page_money_figures_match_notebook_13`, `test_front_page_headline_numbers_follow_the_data`. Five analysis figures from notebooks 11–13 are still typed and listed in the test; they move with BR-14 and BR-15 (Enhancements #17). The README numbers are typed (Enhancements #7); the deck's are typed into the slides (Enhancements #20) |

15 of the 17 rules have a test; BR-14 and BR-15 are left (Enhancements #17).

## 6. Key design decisions

The full record is `DECISIONS.md` (D1–D45). The Development Guide's Decisions table holds the summary.

| Decision | Why, in one line | Decisions table row (date), and `DECISIONS.md`, the project's full decision log | Learning Guide (if any) |
|---|---|---|---|
| Free official data only (D4) | Anyone can check every number | 2026-10-26 | The decisions that shape everything |
| Prices both at the time and after inflation (D5, D27) | Separates "meat got dearer" from "everything did" | 2026-10-26 | The decisions that shape everything |
| One-command refresh that publishes only if checks pass (D31) | Safe, repeatable monthly updates | 2026-11-13 | How the pieces fit |
| Static pages inside the portfolio, not Streamlit (D36, D39) | No server to run | 2026-11-15 | How the pieces fit |
| This project writes only its own site folder (D41) | Clear ownership between projects | 2026-11-16 | Rules for working on this project |
| Keep months that roll off USDA's recent files (D44) | Otherwise the refresh would stop for months | 2026-11-24 | Things that will bite you |

## 7. Quality

- **Tests:** `pytest` runs 34 tests: 11 checks on the committed master table and events file, 13 unit
  tests of the pipeline and checks, 1 security test, and 9 business-rule tests (`tests/test_rules.py`).
  All 34 passed in Claude's workspace on 2026-12-29 (the push hook runs them on the owner's PC too). GitHub Actions runs them on
  every push. They read only committed files, so they need no keys or downloads.
- **Performance and limits:** a full online refresh takes a few minutes, mostly waiting on the services
  (not timed). The NASS API returns at most 50,000 rows per call (`config.NASS_ROW_LIMIT`). The site build
  takes under a minute (not timed).
- **Security:** see Security.md (checklist version 3).
- **Local models used:** none.
- **Coding baseline (standard 3.20):** being adopted (Enhancements #18). Items that don't apply:
  item 8 (seeds), because no code or notebook uses randomness; the event tests compare against ordinary
  months, with no resampling. Notebooks that can't be re-run by the monthly routine: none expected,
  since every notebook reads the committed files or `data/raw/`. This gets confirmed at the first
  re-run.

## 8. Known gaps and code review log

### Known gaps

- Two business rules have no test: BR-14 and BR-15, whose calculations live only in notebooks 11 and 13 (Enhancements #17).
- Package versions aren't pinned and haven't been audited (Enhancements #9, #18).
- No pre-commit hooks yet: Ruff, gitleaks and the notebook check (Enhancements #18).
- Some outside scripts on the notebook pages load without integrity checks (Enhancements #10), and the
  pages have inline scripts (#14).
- The README's numbers and the deck's numbers are typed, not filled from saved results (Enhancements #7, #20).
- `app/` placeholder and `streamlit` are unused (Enhancements #6).

### Code reviews

None yet. Reviews come from Local-LLM-Lab under IntelliDec Desk's Code-Review-Agreement.md and are
saved in `docs/code-reviews/`.

| Date | Reviewer | Scope | Worth doing | Already fine | Wrong | Tasks created | Review |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — |
