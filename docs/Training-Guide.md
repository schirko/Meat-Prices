# Training Guide — Meat Price Explorer

Step-by-step instructions to set up, run and publish this project from a known-good
state, without rebuilding anything from scratch. For rebuilding from nothing, see
`Fallback-Guide.md`; for anything outside the PC (server, DNS, accounts), see
`Disaster-Recovery.md`.

All commands are for Windows PowerShell in PyCharm's terminal.

## 1. What you need

| Item | Where it lives |
|---|---|
| Project folder | `B:\Development\Python\meat-prices` (GitHub: `schirko/Meat-Prices`) |
| Portfolio folder | `B:\Development\Python\Schirko` (the site is built into `scott\meat-prices\`) |
| Python | 3.14 on the owner's PC (GitHub Actions tests on 3.12) |
| API keys | `.env` in the project folder: `BLS_API_KEY`, `NASS_API_KEY` (free; never committed) |
| Site folder setting | `SITE_DIR` in `.env` (see `.env.example`) |
| The presentation | The "Why Does Meat Cost So Much Now?" Claude Slides deck (Share → Export) |

## 2. Open the project and activate the environment

```
cd B:\Development\Python\meat-prices
.venv\Scripts\Activate.ps1
```

The prompt should start with `(.venv)`. If it doesn't:

- **"Running scripts is disabled":** run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again.
- **No `.venv` folder, or it was made before a folder move:** a venv stores its own path and breaks when moved. Rebuild it:

```
Remove-Item -Recurse -Force .venv
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt -r requirements-test.txt
```

Then in PyCharm: Settings → Project → Python Interpreter → Add Local Interpreter → Select existing →
`.venv\Scripts\python.exe`, and Settings → Tools → Terminal → tick **Activate virtualenv**.

**Check:** `python -m pytest -q` ends with `24 passed`.

## 3. Monthly refresh (the routine job)

BLS publishes the previous month's prices around the 10th–13th; USDA a few days later.
Run this after mid-month.

**Step 1: refresh the data and test it.**

```
.venv\Scripts\Activate.ps1
cd B:\Development\Python\meat-prices
python -m src.refresh
python -m pytest -q
```

The last line of the refresh should say `Published`. If a check fails, nothing is replaced;
read `data\processed\REFRESH_REPORT.md` for which check stopped it (example: D44).

**Step 2: re-run the analysis notebooks** (07–13). In PyCharm open each and use Run All,
or run them all at once:

```
foreach ($nb in Get-ChildItem notebooks\0[7-9]*.ipynb, notebooks\1*.ipynb | Sort-Object Name) { jupyter nbconvert --to notebook --execute --inplace $nb.FullName }
```

**Step 3: update the write-ups.** Ask Claude to read the new results and update the
README, `docs/FINDINGS.md`, the site's year notes and the presentation (charts from
`python -m src.presentation_charts`, numbers on the slides).

**Step 4: re-export the presentation.** First delete the old exports, keeping the README:

```
Get-ChildItem presentation -File | Where-Object Name -ne 'README.md' | Remove-Item
```

Then in the deck: Share → Export → PDF, and Share → Export → PowerPoint, saving both into
`presentation\` (any name). If the menu offers HTML, export that too; if not, the build makes
the web version from the slides.

**Step 5: rebuild the README charts and the site, then push both projects.**

```
.venv\Scripts\Activate.ps1
cd B:\Development\Python\meat-prices
python -m src.readme_charts
python -m src.build_site
python -m pytest -q
git add -A README.md docs src presentation notebooks data/processed
git commit -m "<Month> 2026 data refresh"
git push
```

```
.venv\Scripts\Activate.ps1
cd B:\Development\Python\Schirko
git add -A scott/meat-prices
git commit -m "Meat Price Explorer: <Month> 2026 data"
git push
```

**Step 6: check the live site.** Coolify redeploys on push; if the page hasn't changed after a
few minutes, click Redeploy in Coolify and hard-refresh (Ctrl+F5). The footer's "Data through"
should name the new month, and the presentation section should show four downloads.

## 4. What the build prints (and what to look for)

`python -m src.build_site` prints each step. Look for:

- `Presentation:` followed by the PDF, PowerPoint and slide images, and either the HTML or
  "made meat-prices-story.html from the slide images". If it says "no exported presentation
  files", the exports aren't in `presentation\`.
- `milestones: All 9 milestones done · …` (read from `docs/Site-Milestones.md`).
- `Wrote index.html (data through <month>)`.

## 5. Rules that always apply

- Never edit `B:\Development\Python\Schirko\scott\index.html` (the portfolio page); this project
  writes only inside `scott\meat-prices\` and its screenshot (D41).
- Never commit `.env` or paste keys into chat or docs.
- Before editing a doc Claude changed, use File → Reload All from Disk in PyCharm.

## 6. Upkeep

Recurring jobs. Log each one in the Development Guide's change log.

| How often | Job | How |
|---|---|---|
| Monthly, after mid-month | Data refresh (also the live check of every data service: BLS, USDA ERS, USDA NASS, Drought Monitor) | Section 3. A changed or retired service stops the refresh at its checks |
| Monthly | Coding baseline routine: security check of the packages and a re-run of every notebook | `python -m pip_audit -r requirements.txt` and `python -m pip_audit -r requirements-dev.txt` (the tools need checking too), then `python baseline\rerun_notebooks.py` (runs each notebook in a temporary folder; the saved notebooks aren't changed). Each problem becomes a task |
| Monthly | Dependency updates | `python -m pip list --outdated`; change a version in `requirements.txt` on purpose, reinstall, run the tests and pip-audit |
| Monthly | Backup check | The repo on GitHub matches the PC (`git status`, `git log -1`); keep the old `data\raw\ers_*` folders (D44) |
| Quarterly | Restore test | Fresh clone and full test run, recorded in Disaster-Recovery.md, Restore tests |
| Quarterly | Link check | Open the front page, explorer, a notebook, the docs and each download |
| Yearly | Review | The goals in Project-Brief.md, and what to improve next |

Certificates, the domain and site speed belong to schirko.com (the Schirko project).
