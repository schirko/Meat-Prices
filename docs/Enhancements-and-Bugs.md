# Enhancements and Bugs — Meat Price Explorer

The one task list for this project. Numbers are never reused or renumbered. Open items
are below; finished ones move to Closed with the date and how they were checked.
The first items come from the milestone plan (`MILESTONES.md`, `Site-Milestones.md`).

**Priority:** High = do next, it affects what people see or a secret; Medium = do soon, it closes a
gap or a standard; Low = when there's time, an improvement.

## Open

| # | Type | Description | Priority |
|---|---|---|---|
| 1 | Enhancement | Scheduled monthly refresh (plan item 6.5, Parked). `deploy/monthly_refresh.sh` exists but isn't installed. Since D36 a refresh also means rebuilding the site, re-exporting the presentation and pushing two repos, so it needs a machine with the API keys and push access. Until then it's run by hand each month (Training-Guide.md, "Monthly refresh"). | Low |
| 2 | Task | Owner: pass to the portfolio project the portfolio card changes, owned by the portfolio project (D41): badge to "Live", add a "▶ Presentation" button (`/scott/meat-prices/#presentation`), GitHub link to `https://github.com/schirko/Meat-Prices`, Notebooks button to `/scott/meat-prices/notebooks/`. Handoff text given to the owner; check the live card once done. | Medium |
| 6 | Enhancement | Housekeeping: remove the unused `app/` placeholder and `streamlit` from `requirements.txt` (the app became the site's explorer page, D39). | Low |
| 7 | Enhancement | Optional: make the README's "Key findings" numbers fill in automatically from `src.readme_charts` (as the site's front page already does), so a refresh can't leave them stale. | Low |
| 8 | Process | PyCharm has several times saved an older open copy of a doc over a newer one (DECISIONS.md, FINDINGS.md). Use File → Reload All from Disk before editing; check `git diff` before each commit. | Medium |
| 9 | Security | Security checklist S20, S21: pin the package versions (a lock file or pinned requirements), run `pip-audit` on them, and record a monthly update date in the Development Guide. | Medium |
| 10 | Security | Security checklist S24: load the notebook pages' outside scripts with integrity checks or serve them from the site, and consider self-hosting the fonts (also removes a processor from the privacy list). | Medium |
| 11 | Security | Owner: security checklist S46: confirm Dependabot alerts are on in the GitHub repository's security settings, and record the date. | Medium |
| 12 | Security | Owner: security checklist S53: run the checklist's listening-ports command on the PC while Jupyter is running (PyCharm and nbconvert) and record that it listens only on this PC. | Medium |
| 13 | Security | Security checklist S36: run an automated scan (for example OWASP ZAP baseline) against the project's pages, and record the date and result. | Low |
| 14 | Security | Security checklist S11: remove the inline scripts from this project's pages (move them to script files), so the host (schirko.com) can use a strict Content Security Policy. This project's own code, not a shared task (Desk answer, 2026-12-23). | Low |

## Closed

| # | Type | Description | Priority | Closed |
|---|---|---|---|---|
| 3 | Bug | Notebook 07 showed the Windows user folder in a saved warning. Fixed 2026-12-19: the month labels now convert to text first (same labels, no warning) and the saved warning was removed. Checked: no notebook contains the path. Earlier git history still holds the old output (a folder name only). | Medium | 2026-12-19 |
| 5 | Enhancement | November 2026 refresh carried through: notebooks 07–13 re-run; README, FINDINGS.md, the year notes and the presentation updated (2026-12-19). Checked: every changed number against the notebook output. | High | 2026-12-19 |
| 4 | Decision | Whether the owner may be named on this project's pages. Answered by the owner through the Desk (2026-12-22): yes, pages on the employer portfolio at schirko.com/scott may name the owner; documents still use "the owner" (rule 13, applied 2026-12-23). | Medium | 2026-12-23 |
| 15 | Docs | Finished adopting the Project Documents Standard v11: rule 13 (roles in documents, README and code comments); Development Guide Overview, Tech stack and Decisions; Disaster-Recovery Emergency plan and Restore tests; Training-Guide Upkeep; Learning Guide rules; README link to the Development Guide. Checked by searching every document for names and reading each section against the standard. | Medium | 2026-12-23 |
| 16 | Docs | Owner pasted the shared Claude instructions (now version 15) into the instructions box; "Instructions: 15" recorded in Site-Milestones.md. | Medium | 2026-12-23 |
| — | — | Items finished before this list existed are recorded in the progress log of `MILESTONES.md` and in `Beginning-End-Development-Guide.md`. | — | — |
