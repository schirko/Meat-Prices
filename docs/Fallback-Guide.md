# Fallback Guide — Meat Price Explorer

How to rebuild the project's code and local setup from scratch: a new PC, a wiped drive,
or a broken folder. For anything outside the PC (server, DNS, accounts), see
[Disaster-Recovery.md](Disaster-Recovery.md).

## What can be lost, and where it comes back from

| Thing | Comes back from |
|---|---|
| Code, notebooks, docs, processed data, presentation exports | GitHub: `schirko/Meat-Prices` |
| Raw downloads (`data/raw/`, not in git) | Re-downloaded by `python -m src.refresh` |
| API keys (`.env`, not in git) | Re-issued free by BLS and NASS (links in `.env.example`) |
| The published site | Rebuilt by `python -m src.build_site` into the Schirko repo |
| The presentation deck | The Claude Slides artifact; exports are also in git |

## Steps

1. **Install Python** (3.12 or later) and Git.
2. **Get the code:**

```
cd B:\Development\Python
git clone https://github.com/schirko/Meat-Prices.git meat-prices
cd meat-prices
```

3. **Make the environment:**

```
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt -r requirements-test.txt
```

4. **Add the keys:** `copy .env.example .env`, then fill in `BLS_API_KEY`, `NASS_API_KEY` and
   `SITE_DIR` (the Schirko folder; see `.env.example`).
5. **Check it works without downloading anything:**

```
python -m pytest -q
python -m src.refresh --offline --dry-run
```

`--offline` needs the raw files; on a fresh clone skip it and run `python -m src.refresh`
to download them. Expect 24 tests to pass.

6. **Rebuild the site** (needs the Schirko repo cloned next to it):

```
python -m src.build_site
```

7. **PyCharm:** open the folder, set the interpreter to `.venv\Scripts\python.exe`, tick
   Settings → Tools → Terminal → Activate virtualenv.

## Known gap after a fresh clone

The price-spread fix (D44) keeps months that roll off USDA's "recent" files by reading
earlier downloads. A fresh clone has none, so the first refresh can stop with "chicken
values missing" for an old month. That's the safety check working. Either wait for USDA's
long-history file to catch up, or restore `data/raw/ers_*` folders from a backup.
