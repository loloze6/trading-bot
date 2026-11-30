"""Tests of common/regime.py (common/regime.md): names, the ages, the states, step 3's vetoes, the measures."""
import gzip
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regime as R  # noqa: E402


def test_an_idea_names_its_trend_its_agitation_or_both():
    assert R.regime_name("Falling, agitated market") == "falling agitated"
    assert R.regime_name("choppy") == "choppy" and R.regime_name("calm") == "calm"
    assert R.regime_name("none") is None and R.regime_name("rising falling") is None and R.regime_name(None) is None
    assert len(R.REGIMES) == 6


def test_an_age_counts_the_side_held_capped_and_unknown_before_its_history():
    side = pd.Series([True, True, False, False, False, True])
    known = pd.Series([False, True, True, True, True, True])
    age = R.side_age(side, known, 2)
    assert age.isna().tolist() == [True, True, False, False, False, False]
    assert age.tolist()[2:] == [-1.0, -2.0, -2.0, 1.0]


def test_the_states_follow_the_rule_and_need_220_and_475_days():
    rng = np.random.default_rng(3)
    close = pd.Series(100 * np.cumprod(1 + np.concatenate([rng.normal(0.004, 0.01, 400), rng.normal(-0.004, 0.04, 400)])))
    st = R.coin_regime(close)
    assert (st.trend.iloc[:219] == "unknown").all() and st.trend.iloc[219] != "unknown"
    assert (st.agitation.iloc[:474] == "unknown").all()
    age = R.trend_age(close)
    assert ((st.trend == "rising") == (age >= 20)).all() and ((st.trend == "falling") == (age <= -20)).all()
    assert set(st.regime.unique()) <= set(R.REGIMES) | {"unknown"}
    assert (R.in_regime(st, "rising") == (st.trend == "rising")).all() and R.in_regime(st, None).all()


def test_step_3_s_vetoes_and_components_in_bars():
    assert R.vetoes("falling calm") == [("regime_trend", [("lte", -20)]), ("regime_agitation", [("lte", -20)])]
    assert R.vetoes("choppy", 24) == [("regime_trend", [("gt", -480), ("lt", 480)])]
    c = R.components(1)
    assert c["regime_agitation"]["params"] == {"vol_period": 90, "lookback_period": 365, "max_bars": 20}
    assert R.history_bars("rising") == 220 and R.history_bars("calm") == 475 and R.history_bars(None) == 0


def test_the_measures_of_a_record(tmp_path):
    days = pd.date_range("2020-01-01", periods=600, freq="D")
    close = pd.Series(100 * np.cumprod(1 + np.random.default_rng(5).normal(0.002, 0.02, 600)))
    data = tmp_path / "data"; data.mkdir()
    pd.DataFrame({"timestamp": days.strftime("%Y-%m-%dT00:00:00Z"), "close": close}).to_csv(data / "kraken_AUSD_1d.csv", index=False)
    rec = tmp_path / "rec"; rec.mkdir()
    pos = np.where(np.arange(600) % 3 == 0, 0.5, 0.0)
    b = pd.DataFrame({"coin": "AUSD", "window": "w1", "timestamp": days.strftime("%Y-%m-%dT00:00:00Z"), "position": pos, "value": 1000 + np.arange(600)})
    with gzip.open(rec / "chart_bars.csv.gz", "wt") as f:
        b.to_csv(f, index=False)
    m = R.record_measures(rec, data)
    assert m["coin_days"] == 600 and m["days_in_position"] == 200
    for el, e in m["elements"].items():
        assert abs(sum(r["share"] for r in e["states"].values()) - 1) < 1e-3
        assert sum(r["days_in_position"] for r in e["states"].values()) == 200
    assert m["elements"]["trend"]["states"]["unknown"]["share"] == round(219 / 600, 4)
    assert "## The regime" in R.measures_md(m)
