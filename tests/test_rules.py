"""Tests for business rules in docs/Technical-Design.md that had none (Enhancements #17).

BR-11: the refresh publishes only when every check passes.
BR-12: drought is weighted by beef cows in the states that hold 75% of them.
BR-17: numbers on the front page come from the data, not from typing.
"""

import json
import re

import pandas as pd
import pytest

from src import checks, config, drought, readme_charts, refresh

# ---- BR-11: the refresh publishes only when every check passes (D31) ---------------------------


@pytest.fixture
def fake_project(tmp_path, monkeypatch):
    """A throwaway data/processed and docs folder, each holding the "current" files."""
    processed, docs = tmp_path / "processed", tmp_path / "docs"
    processed.mkdir()
    docs.mkdir()
    for name in refresh.PROCESSED_FILES:
        (processed / name).write_text("current", encoding="utf-8")
    (docs / "DATA_DICTIONARY.md").write_text("current", encoding="utf-8")
    monkeypatch.setattr(refresh.config, "PROCESSED_DIR", processed)
    monkeypatch.setattr(refresh.config, "DOCS_DIR", docs)

    def build_all(out_dir, log):
        """Stands in for the real build: writes "new" versions of every file."""
        for name in refresh.PROCESSED_FILES:
            (out_dir / name).write_text("new", encoding="utf-8")
        (out_dir / "DATA_DICTIONARY.md").write_text("new", encoding="utf-8")
        table = pd.DataFrame({"x": [1.0]}, index=pd.DatetimeIndex(["2026-11-01"]))
        return table, pd.Timestamp("2026-11-01"), {}

    monkeypatch.setattr(refresh, "build_all", build_all)
    # The change summary reads the current master table; these fake files aren't one.
    monkeypatch.setattr(refresh, "compare_with_current", lambda table: ["(change summary skipped in this test)"])
    return processed, docs


def current_files(processed, docs):
    files = [processed / name for name in refresh.PROCESSED_FILES] + [docs / "DATA_DICTIONARY.md"]
    return {f.read_text(encoding="utf-8") for f in files}


def test_refresh_does_not_publish_when_a_check_fails(fake_project, monkeypatch):
    processed, docs = fake_project
    monkeypatch.setattr(refresh.checks, "run_all", lambda table, text: {"check_ranges": ["beef_price: too high"]})
    assert refresh.main(["--offline"]) == 1
    assert current_files(processed, docs) == {"current"}
    report = (processed / "REFRESH_REPORT.md").read_text(encoding="utf-8")
    assert "NOT published" in report
    assert "check_ranges" in report


def test_refresh_does_not_publish_when_the_build_fails(fake_project, monkeypatch):
    processed, docs = fake_project

    def broken_build(out_dir, log):
        raise ValueError("a source changed its format")

    monkeypatch.setattr(refresh, "build_all", broken_build)
    assert refresh.main(["--offline"]) == 2
    assert current_files(processed, docs) == {"current"}


def test_refresh_dry_run_does_not_publish(fake_project, monkeypatch):
    processed, docs = fake_project
    monkeypatch.setattr(refresh.checks, "run_all", lambda table, text: {})
    assert refresh.main(["--offline", "--dry-run"]) == 0
    assert current_files(processed, docs) == {"current"}


def test_refresh_publishes_when_every_check_passes(fake_project, monkeypatch):
    processed, docs = fake_project
    monkeypatch.setattr(refresh.checks, "run_all", lambda table, text: {})
    assert refresh.main(["--offline"]) == 0
    assert current_files(processed, docs) == {"new"}


# ---- BR-12: drought weights (D26) --------------------------------------------------------------


def nass_states(rows):
    """Quick Stats' answer for beef cows by state, in its own shape (values as text with commas)."""
    return {
        "data": [
            {
                "state_name": name,
                "state_alpha": alpha,
                "state_fips_code": fips,
                "Value": value,
                "domain_desc": domain,
            }
            for name, alpha, fips, value, domain in rows
        ]
    }


def test_drought_weights_keep_the_states_holding_75_percent_of_beef_cows():
    raw = nass_states(
        [
            ("TEXAS", "TX", "48", "4,000,000", "TOTAL"),  # 40% of the U.S. herd
            ("OKLAHOMA", "OK", "40", "2,000,000", "TOTAL"),  # 60% so far
            ("MISSOURI", "MO", "29", "1,500,000", "TOTAL"),  # 75%: the target is reached here
            ("NEBRASKA", "NE", "31", "1,400,000", "TOTAL"),
            ("SOUTH DAKOTA", "SD", "46", "600,000", "TOTAL"),
            ("OTHER STATES", "", "98", "500,000", "TOTAL"),  # counted in the U.S. total, never kept
            ("TEXAS", "TX", "48", "9,999,999", "OPERATIONS WITH INVENTORY"),  # not a TOTAL row: ignored
        ]
    )
    kept = drought.state_weights(raw)
    assert list(kept["state_alpha"]) == ["TX", "OK", "MO"]
    assert kept["share_of_us_pct"].sum() == pytest.approx(75.0)
    assert kept["weight"].sum() == pytest.approx(1.0)
    assert kept.loc[kept["state_alpha"] == "TX", "weight"].iloc[0] == pytest.approx(4.0 / 7.5)
    assert set(kept["weight_year"]) == {config.DROUGHT_WEIGHT_YEAR}


def test_drought_weights_use_the_fixed_2019_weights_and_75_percent_target():
    """D26 fixes both on purpose, so the drought series means the same thing in every year."""
    assert config.DROUGHT_WEIGHT_YEAR == 2019
    assert config.DROUGHT_COVERAGE_TARGET == 75


# ---- BR-17: numbers on the front page come from the data (coding baseline item 10) -------------

TEMPLATE = config.PROJECT_ROOT / "src" / "site_template.html"

# Numbers still typed into the front page's text. Each is an analysis result from notebooks 11-13;
# they move into the build with BR-14 and BR-15 (Enhancements #17). Any other typed number fails.
STILL_TYPED = {
    "11%": "2026 beef gap above what the herd predicts (notebook 13)",
    "1%": "the elasticity sentence: a 1% smaller herd (a unit, not a result)",
    "1.8%": "real beef price per 1% smaller herd (notebook 12)",
    "40%": "share of the herd loss explained by drought (notebook 12)",
    "11–17%": "COVID closures' shift in all three meats (notebook 11)",
}


def typed_numbers(html):
    """Percentages and dollar amounts written in the page's text (not ${...} placeholders, not CSS)."""
    body = html.split("<body", 1)[1]
    text = re.sub(r"<[^>]+>", " ", body)
    text = re.sub(r"\$\{[a-z_0-9]+\}", " ", text)  # filled in by the build
    found = re.findall(r"\$\$\d[\d.,]*|\b\d[\d.,–-]*%", text)
    return set(found)


def test_front_page_has_no_typed_numbers_beyond_the_known_list():
    found = typed_numbers(TEMPLATE.read_text(encoding="utf-8"))
    unexpected = found - set(STILL_TYPED)
    assert not unexpected, f"typed into site_template.html; fill from the data instead: {sorted(unexpected)}"


@pytest.fixture(scope="module")
def master():
    return checks.load_master(config.PROCESSED_DIR / "master_monthly.csv")


@pytest.fixture(scope="module")
def notebook13_money_table():
    """Notebook 13's saved 'who got the money' table (cell 9), as text."""
    nb = json.loads((config.PROJECT_ROOT / "notebooks" / "13_verdict.ipynb").read_text(encoding="utf-8"))
    for cell in nb["cells"]:
        if cell["cell_type"] == "code" and "dollars_by_stage" in "".join(cell["source"]):
            for out in cell.get("outputs", []):
                text = "".join(out.get("data", {}).get("text/plain", ""))
                if "packer / processor" in text:
                    return text
    pytest.fail("notebook 13's money table not found")


def test_front_page_money_figures_match_notebook_13(master, notebook13_money_table):
    """The build's rancher and packer figures equal the ones notebook 13 saved (and the deck shows)."""
    n = readme_charts.summary_numbers(master)
    base = master["cpi_all_items"].last_valid_index()
    packer_row = re.search(r"packer / processor\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", notebook13_money_table)
    assert packer_row, "packer row not found in notebook 13's table"
    nb_2019, nb_latest = float(packer_row.group(1)), float(packer_row.group(3))
    assert n["packer part of a pound of beef, 2019 ($)"] == pytest.approx(nb_2019, abs=0.005)
    assert n[f"packer part of a pound of beef, {base.year} ($)"] == pytest.approx(nb_latest, abs=0.005)
    parts = readme_charts.beef_parts_by_stage(master)
    rise = parts.loc[base.year] - parts.loc[2019]
    assert n["rancher part of beef's real rise since 2019 (%)"] == round(rise["rancher"] / rise.sum() * 100)


def test_front_page_headline_numbers_follow_the_data(master):
    """The headline figures are computed from the master table at build time."""
    n = readme_charts.summary_numbers(master)
    base = master["cpi_all_items"].last_valid_index()
    y15 = master.loc["2015"]
    assert n["latest month"] == f"{base:%B %Y}"
    for meat in ["beef", "pork", "chicken"]:
        expected = (master.loc[base, f"{meat}_price"] / y15[f"{meat}_price"].mean() - 1) * 100
        assert n[f"{meat} nominal change since 2015 (%)"] == round(expected)
    cpi = (master.loc[base, "cpi_all_items"] / y15["cpi_all_items"].mean() - 1) * 100
    assert n["all prices change since 2015 (%)"] == round(cpi)
