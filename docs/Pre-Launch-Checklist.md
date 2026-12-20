# Pre-Launch Checklist — Meat Price Explorer

The site launched on 2026-11-15 (Milestone 7). This list is now run before each publish
(monthly refreshes and site changes), so nothing goes live broken or stale.

## Every publish

- [ ] `python -m pytest -q` passes (24 tests)
- [ ] `data\processed\REFRESH_REPORT.md` says all checks passed (after a refresh)
- [ ] Notebooks 07–13 re-run after a refresh
- [ ] README, `docs/FINDINGS.md` and the presentation show the same latest month and numbers
- [ ] `presentation\` holds only the new exports (old ones deleted first)
- [ ] `python -m src.build_site` lists four presentation downloads and the milestone line
- [ ] No `.env`, keys or personal paths in `git diff`
- [ ] `scott/index.html` not touched
- [ ] Both repos pushed (meat-prices and Schirko)
- [ ] Live site: footer shows the new month; four downloads work; explorer opens; a notebook opens
- [ ] Portfolio screenshot retaken if the top of the front page changed

## Launch items (done 2026-11-15)

- [x] Every page has the noindex tag and the shared back bar
- [x] All links to portfolio pages are absolute (`/scott/...`)
- [x] Screenshot in `scott/images/screenshots/meat-prices.png`
- [x] Card details handed to the portfolio project
