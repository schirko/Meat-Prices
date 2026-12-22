# Security — Meat Price Explorer

Every security measure and check for this project. The site is static and read-only:
no accounts, forms, cookies, database or user data, so the main risks are leaking a
secret or personal detail, and publishing something by mistake.

## Measures

| # | Measure | How it's done | Ref |
|---|---|---|---|
| 1 | API keys never in git | Keys live only in `.env`, which `.gitignore` excludes; `.env.example` has empty values | D10 |
| 2 | Tests need no secrets | GitHub Actions runs on committed files only | D29 |
| 3 | Not indexed by search engines | `noindex, nofollow` meta tag on every generated page; the server also sends `X-Robots-Tag` | D35, D36 |
| 4 | Writes only its own folder | The build checks `SITE_DIR` before writing and never touches `scott/index.html` | D41 |
| 5 | Old files can't linger on the site | The build empties `scott/meat-prices/presentation/` before copying | D43 |
| 6 | Outside files kept to well-known sources | Front page and explorer: only their own inline code, plus fonts from Google Fonts. Notebook pages (Jupyter's export template) load MathJax and require.js from cdnjs.cloudflare.com. Nothing else is loaded from outside | — |
| 7 | Read-only site | No forms, logins, cookies or uploads | D39 |
| 8 | Public repo reviewed | No keys or email addresses in tracked files | this doc |

## Checks

| Date | Check | Result |
|---|---|---|
| 2026-12-19 | Search tracked files for keys, `.env` and email addresses | No keys, `.env` not tracked, no email addresses |
| 2026-12-19 | Search tracked files for personal paths | One found: notebook 07's saved warning shows the Windows user folder. Logged as Enhancements-and-Bugs #3; fixed the same day |
| 2026-12-19 | Built front page: noindex tag and back bar present | Present |
| 2026-12-19 | Outside scripts and stylesheets on the built pages | Google Fonts (front page); MathJax and require.js from cdnjs (notebook pages); nothing else |

## Before each publish

Run the "Every publish" list in `Pre-Launch-Checklist.md`.
