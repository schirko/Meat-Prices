# Disaster Recovery — Meat Price Explorer

How to rebuild this project's own part of everything outside the owner's PC. For the code
and local setup, see [Fallback-Guide.md](Fallback-Guide.md). The server every site shares (the
OVHcloud VPS, the Coolify install, the firewall, server backups and the GitHub account) is recovered
once, in IntelliDec Desk's `B:\Development\Python\IntelliDec-Desk\docs\Shared-Infrastructure-Recovery.md`;
this document links there rather than repeating it.

No secrets are written here. Keys and passwords live only in `.env` on the PC or in
Coolify's environment variables.

## What runs where

| Piece | Where | Notes |
|---|---|---|
| Code repository | GitHub, `schirko/Meat-Prices` (public) | Renamed from `meat-prices` 2026-12-11; GitHub redirects the old address |
| Automated tests | GitHub Actions (`.github/workflows/tests.yml`) | No keys needed: the tests read committed files only |
| Published site | `schirko.com/scott/meat-prices/`, static files in the `schirko/Schirko` repo under `scott/meat-prices/` | Served by schirko.com's Coolify app (the Schirko project) |
| VPS and Coolify | Shared by every site: see Shared-Infrastructure-Recovery.md | Coolify redeploys the Schirko site on each push to GitHub |
| Search engines | Blocked: every response sends `X-Robots-Tag: noindex…`, and every page has a noindex tag | The header is set by schirko.com (the Schirko project); the tag by this project's build |
| Presentation | Claude Slides artifact in the owner's Claude account; exports committed in `presentation/` | |
| Database, email, user accounts | None | The site is static and read-only |
| Scheduled jobs | None installed | Monthly refresh runs by hand (Enhancements-and-Bugs #1) |

## If the live site is down or wrong

1. Check the latest Schirko commit is on GitHub (`git log -1` in the Schirko folder, then GitHub).
2. In Coolify, open the Schirko application → Deployments. Redeploy if the last one failed
   or predates the push.
3. If the server itself is gone, rebuild it from Shared-Infrastructure-Recovery.md (the VPS and
   Coolify) and the Schirko project's Disaster-Recovery.md (its app). This project only needs its
   folder pushed again: run `python -m src.build_site` and push the Schirko repo.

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

## Emergency plan

| What happened | What to do | Who to contact |
|---|---|---|
| The pages are down, the rest of schirko.com works | Check the Schirko repo has `scott/meat-prices/`; rebuild and push it; redeploy in Coolify | — |
| All of schirko.com is down | The site, DNS, certificate and Coolify logs are the Schirko project's and the shared server's: follow their recovery documents | The owner (host, registrar) |
| The pages show wrong or tampered content | Rebuild from git (`python -m src.build_site`) and push; nothing is ever edited on the server | — |
| A key leaked | See Security.md, Incident plan (request a new free key, update `.env`) | BLS, USDA NASS (key re-registration) |
| Spam or bot traffic | Nothing to fill in or post on these pages; rate limits are schirko.com's | The Schirko project |

The domain, DNS records, certificates and Coolify app for schirko.com are recorded in the Schirko
project's own runbook, `B:\Development\Python\Schirko\docs\Disaster-Recovery.md`; the server in Shared-Infrastructure-Recovery.md.

## Restore tests

The site has no database or stored data, so a restore is a rebuild from the repository.

| Date | What was restored | Result |
|---|---|---|
| 2026-12-22 | Fresh clone of `schirko/Meat-Prices` in Claude's workspace; full test suite | 25 tests passed |
| 2026-12-18 | Full data download and rebuild on the owner's PC (November refresh), site rebuilt and pushed | All checks passed; live pages matched the build |

Aim for one each quarter (Training-Guide.md, Upkeep).
