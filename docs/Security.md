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

## Secrets

| Secret | What it's for | Where it lives | Last rotated |
|---|---|---|---|
| BLS_API_KEY | Bureau of Labor Statistics data API (prices, CPI) | Git-ignored `.env` on the owner's PC only | Never (issued 2026-10; free key, no account behind it) |
| NASS_API_KEY | USDA NASS Quick Stats API (herd, slaughter) | Git-ignored `.env` on the owner's PC only | Never (issued 2026-10; free key, no account behind it) |

Nothing else is secret: `SITE_DIR` in `.env` is only a folder path. The site itself holds no
secrets, and the server needs none for this project.

## Privacy and legal

- **Personal data collected:** none. No accounts, forms, cookies, analytics or uploads.
- **Outside processors (what each receives):** Google Fonts (visitors' IP addresses, front page
  fonts); cdnjs.cloudflare.com (visitors' IP addresses, notebook pages' MathJax and require.js);
  the company server (standard web server logs; run by schirko.com, the Schirko project); GitHub (the public
  code; no visitor data).
- **Policies:** the privacy policy and terms for schirko.com belong to the Schirko project.
- **Accessibility target:** WCAG 2.1 AA for the project's own pages.

## Incident plan

1. **Take the pages offline:** remove `scott/meat-prices/` from the Schirko repo (or restore the
   last good commit) and push; Coolify redeploys. The Schirko project owns the site's Coolify app and the
   schirko.com domain; the server, host (OVHcloud) and registrar contacts are in IntelliDec Desk's
   Shared-Infrastructure-Recovery.md.
2. **A key leaked:** request a new BLS or NASS key (links in `.env.example`), replace it in
   `.env`, and check the git history (Security checklist S35). These keys give read access to
   public data only; there's no account or money behind them.
3. **Wrong or tampered content:** rebuild from git (`python -m src.build_site`) and push; the
   source of truth is the meat-prices repo, never files edited on the server.
4. **Telling people:** the site collects no personal data, so there is no one to notify about
   data; if a page published something wrong, correct it and note it in the change log.

## Checklist before each push

- [ ] No `.env` or secret file staged (`git diff --cached --name-only | Select-String -Pattern "\.env|secret|key|credentials"` prints nothing)
- [ ] Tests pass (`python -m pytest -q`)
- [ ] Ignored folders (`data/raw`, `.venv`, `site/`) not staged

<!-- SECURITY CHECKLIST SECTION: copy from this line -->

## Security checklist (checklist version 3)

From the IntelliDec security checklist, `B:\Development\Python\IntelliDec-Desk\docs\Security-Checklist.md`,
which says how to check each item. **Status:** Done, Partly, Not yet, Doesn't apply (with a short reason) or Shared
(the company server, the PC, or in a suite the suite core's Security.md). **Evidence:** where it's set and how it
was checked, with the date, or "see
Controls: <row>"; never a secret, a password, the admin path or the detail of an open weakness. **Task:** the
Enhancements-and-Bugs item for every Partly or Not yet. Not every item applies to every project.
Record `- **Security checklist:** 3` in the Current Status block of Site-Milestones.md when this is filled in
(until then: `- **Security checklist:** — (not yet, see <task ID>)`).

This project is a static, read-only site (no sign-in, payments, email, uploads, database or AI) at
schirko.com/scott/meat-prices.

**Hosted by schirko.com (the Schirko project):** the domain, server, TLS, headers, firewall and uptime
monitoring are set there and recorded in its Security.md. Rows marked "Shared (project: schirko.com)" are
covered by that line; the server itself is in IntelliDec Desk's Shared-Infrastructure-Recovery.md.

Reviewed 2026-12-22; updated 2026-12-23 after the Desk's answers (Hosted by line, the corrected history scan).

### A. Transport and encryption

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S1 | HTTPS everywhere | Site, Server | Shared (project: schirko.com) | See the Hosted by line. The project's pages use only https:// and same-site links (built page checked 2026-12-21) | |
| S2 | TLS hardened | Site, Server | Shared (project: schirko.com) | See the Hosted by line | |
| S3 | Certificates and HSTS | Site, Server | Shared (project: schirko.com) | See the Hosted by line | |

### B. Accounts, sign-in and access

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S4 | MFA on every account that controls the project | All | Shared | GitHub, the registrar, DNS and the hosting account are shared by every project (shared server document). The project's own keys (BLS, NASS) are issued by email with no sign-in account behind them, so there is nothing of its own to put MFA on (checked 2026-12-22) | |
| S5 | Passwords for the project's own users | Accounts | Doesn't apply | No user accounts or sign-in | |
| S6 | Sessions and cookies | Accounts | Doesn't apply | No sign-in; the pages set no cookies | |
| S7 | Authorization on every request | Accounts | Doesn't apply | No accounts; every page is public and read-only | |
| S8 | Sign-in and recovery flows | Accounts | Doesn't apply | No sign-in | |
| S9 | Admin pages | Site, Accounts | Doesn't apply | No admin pages; the site is static files | |

### C. Input handling and application defenses

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S10 | No injection | All with code that takes input | Done | No database, no shell calls (`subprocess`, `shell=True`, `os.system`, `eval`: none in `src/`, `tests/`, `deploy/`, searched 2026-12-22); the pipeline reads only files it downloaded from fixed agency addresses | |
| S11 | No cross-site scripting | Site | Partly | Output escaping done: the explorer escapes text (`esc`) and accepts only allow-listed values from the page address (code read 2026-12-22); all page text comes from the project's own data. The host (schirko.com) sets the Content Security Policy; this project's pages still use inline scripts, which a strict policy would block. Removing them is this project's task | #14 |
| S12 | CSRF protection | Accounts | Doesn't apply | No forms or requests that change anything | |
| S13 | Safe file uploads | Uploads | Doesn't apply | No uploads | |
| S14 | Outbound requests are fenced (SSRF) | All that fetch URLs | Doesn't apply | The pipeline fetches only fixed government addresses set in `src/config.py`; nothing is fetched because of user input (checked 2026-12-22) | |
| S15 | No open redirects | Site | Doesn't apply | No redirects or "next" addresses; static pages | |
| S16 | CORS is narrow | Site, Server | Doesn't apply | No API and no cross-origin requests; static files only | |
| S17 | Errors fail safe | All with code | Done | The refresh builds in a temporary folder and publishes only if every check passes (D31, D44: a failed check left the published data untouched, 2026-11-24); the build checks `SITE_DIR` before writing (D41). The site has no server code of its own | |
| S18 | Webhooks are verified | Payments | Doesn't apply | No payments | |
| S19 | Card data never touches our server | Payments | Doesn't apply | No payments | |

### D. Configuration, software and supply chain

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S20 | Kept up to date and minimal | All | Not yet | | #9 |
| S21 | Dependency scanning | All | Not yet | | #9 |
| S22 | Secure configuration, no defaults | All, Server | Shared (project: schirko.com) | Project side done: no debug server, no accounts or default passwords, generated pages only (2026-12-22). Directory listings, error pages and server services: see the Hosted by line | |
| S23 | Security headers | Site | Shared (project: schirko.com) | See the Hosted by line: the host sets and records the header, CSP included. This project's part (its pages working under a strict policy) is S11 | |
| S24 | Outside scripts kept few and pinned | Site | Partly | Listed 2026-12-19 (see Checks): Google Fonts on the front page; MathJax and require.js from cdnjs on the notebook pages, without integrity checks. The explorer loads nothing from outside | #10 |

### E. Network, infrastructure and perimeter

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S25 | Web Application Firewall | Site, Server | Shared (project: schirko.com) | See the Hosted by line | |
| S26 | Rate limiting, bots and DDoS | Site, Server | Shared (project: schirko.com) | See the Hosted by line. The project has no forms or APIs to rate-limit | |
| S27 | Server hardened | Server (usually Shared) | Shared | Shared (server): to be recorded in the shared document | |
| S28 | Containers | Server | Shared (project: schirko.com) | See the Hosted by line: the container that serves these pages is schirko.com's; this project ships no image of its own | |
| S29 | Database protected | Server | Doesn't apply | No database | |
| S30 | DNS and domain | Site | Shared (project: schirko.com) | See the Hosted by line: the project uses no domain or DNS records of its own | |
| S31 | Email authentication | Email, Site | Shared (project: schirko.com) | See the Hosted by line: the project sends no email | |

### F. Monitoring, detection and recovery

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S32 | Malware and file integrity | Site, Server | Shared (project: schirko.com) | Pages are built from git and deployed by Coolify from the Schirko repo; nothing is edited on the server (D36, D43). Server-side scanning: see the Hosted by line | |
| S33 | Security logging and alerts | Accounts, Server | Doesn't apply | No sign-in, payments or admin actions to log; web server logs: see the Hosted by line | |
| S34 | Backups tested | All with data | Done | All data is public and downloaded again by `python -m src.refresh`. Rebuild test in two parts: a fresh clone in Claude's workspace with 25 tests passing (2026-12-22), and the latest full download and rebuild of the data on the owner's PC (2026-12-18, November refresh). Steps in Fallback-Guide.md | |
| S35 | Secrets managed | All | Done | See Secrets. `.env` git-ignored and never tracked; full git history (55 commits) scanned with the checklist's two-part pattern search 2026-12-23: no matches. Keys stay out of errors: fixed 2026-12-22 so a failed NASS call no longer repeats the address that holds its key, with a test (`tests/test_security.py`); the BLS key is sent in the request body, not the address | |
| S36 | Security testing | Site, Accounts | Partly | Code reviewed against the OWASP Top 10 on 2026-12-22 (this review; one finding fixed, see S35). No automated scan yet | #13 |
| S37 | Incident plan | Site, Accounts | Done | See Incident plan (written 2026-12-22) | |
| S48 | Uptime and health monitoring | Site, Server | Shared (project: schirko.com) | See the Hosted by line | |

### G. Privacy and personal data

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S38 | Personal data inventory and minimization | Accounts, Site | Done | See Privacy and legal: the project collects no personal data (no forms, cookies, analytics or accounts; built pages checked 2026-12-21) | |
| S39 | Deletion and export | Accounts | Doesn't apply | No accounts and no personal data | |
| S40 | Policies match reality | Site | Shared (project: schirko.com) | See the Hosted by line: schirko.com's privacy policy is set there. This project's outside processors are listed in Privacy and legal (Google Fonts, cdnjs: visitors' IP addresses) for that policy | |

### H. AI, Claude and local models

AI is used to build this project (Claude, in development), not inside it: the pipeline, site and notebooks call no
model or AI service, and no model is trained.

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S41 | Outside text is data, never instructions | AI | Doesn't apply | No AI in the project | |
| S42 | Model output is checked before use | AI | Doesn't apply | No AI in the project | |
| S43 | MCP servers and connectors are scoped | AI | Doesn't apply | The project runs no MCP server | |
| S44 | What goes into and comes out of AI services is controlled | AI | Doesn't apply | No AI in the project | |
| S49 | A person approves high-impact actions | AI | Doesn't apply | No AI in the project | |
| S50 | AI supply chain | AI | Doesn't apply | No models or AI components | |
| S51 | Training and retrieval data can be trusted (poisoning) | AI | Doesn't apply | No training or retrieval | |
| S52 | Hidden context is assumed public | AI | Doesn't apply | No prompts or tool descriptions | |
| S53 | Local servers aren't exposed | AI, Local | Done | This project starts no server of its own: notebooks run in PyCharm, whose Jupyter server is a PC tool (Shared, PC); `build_site` exports saved notebooks without starting one; the baseline's notebook re-run uses a local kernel only. Listening-port check run by the owner 2026-12-30 with a notebook open in PyCharm: every Jupyter/Python line for this project listens on 127.0.0.1 only. The check also showed one Python program from outside this project listening on the network; it was reported to the owner for the PC's own record (S47) | |

### I. Code, repository and the PC

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S45 | Before each push | All | Done | See Checklist before each push (secret-pattern line added 2026-12-22) | |
| S46 | Repository settings | All | Done | Public on purpose: the code is shown to employers (D36). Dependabot alerts turned on by the owner 2026-12-30 (Settings → Advanced Security). GitHub runs secret scanning on public repositories; the whole history was also scanned 2026-12-23 (see S35), and gitleaks now checks every commit (coding baseline, 2026-12-29). No deploy keys or tokens: the owner pushes with his own sign-in | |
| S47 | The PC | All (Shared) | Shared | Recorded once for the PC in IntelliDec Desk's Security.md | |

<!-- SECURITY CHECKLIST SECTION: to this line -->

