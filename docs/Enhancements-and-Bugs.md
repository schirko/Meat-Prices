# Enhancements and Bugs — Meat Price Explorer

The one task list for this project. Numbers are never reused or renumbered. Open items
are below; finished ones move to Closed with the date and how they were checked.
The first items come from the milestone plan (`MILESTONES.md`, `Site-Milestones.md`).

## Open

| # | Type | Description | Priority |
|---|---|---|---|
| 1 | Enhancement | Scheduled monthly refresh (plan item 6.5, Parked). `deploy/monthly_refresh.sh` exists but isn't installed. Since D36 a refresh also means rebuilding the site, re-exporting the presentation and pushing two repos, so it needs a machine with the API keys and push access. Until then it's run by hand each month (Training-Guide.md, "Monthly refresh"). | Low |
| 2 | Task | Portfolio card changes, owned by the portfolio project (D41): badge to "Live", add a "▶ Presentation" button (`/scott/meat-prices/#presentation`), GitHub link to `https://github.com/schirko/Meat-Prices`, Notebooks button to `/scott/meat-prices/notebooks/`. Handoff text given to Scott; check the live card once done. | Medium |
| 4 | Decision | Project instructions say Scott's name stays off public sites and the footer names IntelliDec LLC, but this is a personal portfolio page and its byline, footer and README name Scott (by design, D40–D41). Scott to confirm the portfolio is the exception, or say what to change. | Medium |
| 6 | Enhancement | Housekeeping: remove the unused `app/` placeholder and `streamlit` from `requirements.txt` (the app became the site's explorer page, D39). | Low |
| 7 | Enhancement | Optional: make the README's "Key findings" numbers fill in automatically from `src.readme_charts` (as the site's front page already does), so a refresh can't leave them stale. | Low |
| 8 | Process | PyCharm has several times saved an older open copy of a doc over a newer one (DECISIONS.md, FINDINGS.md). Use File → Reload All from Disk before editing; check `git diff` before each commit. | Medium |
| 9 | Security | Security checklist S20, S21: pin the package versions (a lock file or pinned requirements), run `pip-audit` on them, and record a monthly update date in the Development Guide. | Medium |
| 10 | Security | Security checklist S24: load the notebook pages' outside scripts with integrity checks or serve them from the site, and consider self-hosting the fonts (also removes a processor from the privacy list). | Medium |
| 11 | Security | Security checklist S46: confirm Dependabot alerts are on in the GitHub repository's security settings, and record the date. | Medium |
| 12 | Security | Security checklist S53: run the checklist's listening-ports command on the PC while Jupyter is running (PyCharm and nbconvert) and record that it listens only on this PC. | Medium |
| 13 | Security | Security checklist S36: run an automated scan (for example OWASP ZAP baseline) against the project's pages, and record the date and result. | Low |
| 14 | Security | Security checklist S11, S23: make the pages work under a strict Content Security Policy (move inline scripts to files or publish their hashes), coordinated with the portfolio project, which sets the headers. | Low |
| 15 | Docs | Finish adopting the Project Documents Standard v11 (the Docs standard line reads "11 (partial, see #15)"): rule 13 (refer to people by role in the documents and README; the site's own byline and footer are a question for the owner, see #4); Development Guide sections "Tech stack and outside services" and "Decisions"; Disaster-Recovery "Emergency plan" and "Restore tests"; Training-Guide "Upkeep"; Learning Guide "Rules for working on this project"; README links to the Development Guide. Then change the line to 11. | Medium |
| 16 | Docs | Owner: paste version 13 of the shared Claude instructions into this Claude project's instructions box; then add "- **Instructions:** 13" to the Current Status block of Site-Milestones.md. | Medium |

## Closed

| # | Type | Description | Priority |
|---|---|---|---|
| 3 | Bug | Notebook 07 showed the Windows user folder in a saved warning. Fixed 2026-12-19: the month labels now convert to text first (same labels, no warning) and the saved warning was removed. Checked: no notebook contains the path. Earlier git history still holds the old output (a folder name only). | Medium |
| 5 | Enhancement | November 2026 refresh carried through: notebooks 07–13 re-run; README, FINDINGS.md, the year notes and the presentation updated (2026-12-19). Checked: every changed number against the notebook output. | High |
| — | — | Items finished before this list existed are recorded in the progress log of `MILESTONES.md` and in `Beginning-End-Development-Guide.md`. | — |
