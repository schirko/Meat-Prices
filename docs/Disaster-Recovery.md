# Disaster Recovery — Meat Price Explorer

How to rebuild everything outside Scott's PC that this project depends on. For the code
and local setup, see [Fallback-Guide.md](Fallback-Guide.md).

No secrets are written here. Keys and passwords live only in `.env` on the PC or in
Coolify's environment variables.

## What runs where

| Piece | Where | Notes |
|---|---|---|
| Code repository | GitHub, `schirko/Meat-Prices` (public) | Renamed from `meat-prices` 2026-12-11; GitHub redirects the old address |
| Automated tests | GitHub Actions (`.github/workflows/tests.yml`) | No keys needed: the tests read committed files only |
| Published site | `schirko.com/scott/meat-prices/`, static files in the `schirko/Schirko` repo under `scott/meat-prices/` | Served by Scott's VPS |
| VPS | OVHcloud, managed with Coolify | Coolify redeploys the Schirko site on each push to GitHub |
| Search engines | Blocked: every response sends `X-Robots-Tag: noindex…`, and every page has a noindex tag | Set by the Schirko site (portfolio project) |
| Presentation | Claude Slides artifact in Scott's Claude account; exports committed in `presentation/` | |
| Database, email, user accounts | None | The site is static and read-only |
| Scheduled jobs | None installed | Monthly refresh runs by hand (Enhancements-and-Bugs #1) |

## If the live site is down or wrong

1. Check the latest Schirko commit is on GitHub (`git log -1` in the Schirko folder, then GitHub).
2. In Coolify, open the Schirko application → Deployments. Redeploy if the last one failed
   or predates the push.
3. If the server itself is gone, rebuilding the VPS and Coolify belongs to the Schirko
   (portfolio) project's recovery doc; this project only needs its folder pushed again:
   run `python -m src.build_site` and push the Schirko repo.

## If GitHub access is lost

The full project is on the PC. Create a new repo, `git remote set-url origin <new URL>`,
push, and update the links in `README.md` and `src/site_template.html` (as in the 2026-12-11
rename), then rebuild and push the site.

## If the API keys stop working

Re-register for free (links in `.env.example`) and put the new keys in `.env`. Nothing else
stores them.

## If a data source changes or disappears

The refresh stops before replacing anything, and `data/processed/REFRESH_REPORT.md` says
which check failed. The last good data stays published. Fix the download code in `src/`
(one module per source), re-run, and record a decision in `DECISIONS.md`.

## To confirm

- DNS provider and records for schirko.com (owned by the Schirko project's recovery doc).
