"""Tests of common/regime.py (common/regime.md): names, the ages, the states, step 3's vetoes, the measures."""
import gzip
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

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


# The regime's contract (common/regime.md): declared once, computed once in the record, read everywhere.
def test_the_method_is_declared_on_one_line_and_read_back():
    m = R.standard_method()
    line = R.method_text(m)
    assert line.startswith("standard {") and R.declared_method(line) == m
    assert R.declared_method(None) == m and R.declared_method("") == m          # a plan made before: the standard
    with pytest.raises(ValueError):
        R.settings({"name": "other", "settings": {}})                           # a method not built is refused
    wider = {"name": "standard", "settings": {"trend": {"mean": 100, "hold": 10}, "agitation": dict(R.AGITATION_DAYS)}}
    assert R.components(1, wider)["regime_trend"]["params"] == {"period": 100, "max_bars": 10}
    assert R.vetoes("rising", 1, wider) == [("regime_trend", [("gte", 10)])] and R.history_bars("rising", 1, wider) == 110


def price_file(data, coin, n=700, seed=5):
    days = pd.date_range("2018-01-01", periods=n, freq="D")
    close = pd.Series(100 * np.cumprod(1 + np.random.default_rng(seed).normal(0.001, 0.03, n)), index=days)
    pd.DataFrame({"timestamp": days.strftime("%Y-%m-%d"), "close": close.values}).to_csv(data / f"kraken_{coin}_1d.csv", index=False)
    return close


def test_step_4_appends_the_two_columns_and_the_engine_s_stay_as_they_were(tmp_path):
    data = tmp_path / "data"; data.mkdir()
    close = price_file(data, "AUSD")
    rec = tmp_path / "rec"
    rows = {"w1": range(300, 400), "w2": range(500, 600)}
    raw = {}
    for w, idx in rows.items():
        d = rec / "AUSD" / w; d.mkdir(parents=True)
        text = "timestamp,close,debug\n" + "".join(f"{close.index[i]:%Y-%m-%d},{close.iloc[i]},\"{{'a': 1, 'b': 2}}\"\n" for i in idx)
        (d / "bars.csv.gz").write_bytes(gzip.compress(text.encode()))
        raw[w] = text
    assert R.write_columns(rec, "1d", None, data) == (200, 0)
    want = R.coin_regime(close)
    for w, idx in rows.items():
        lines = gzip.decompress((rec / "AUSD" / w / "bars.csv.gz").read_bytes()).decode().splitlines()
        assert lines[0] == "timestamp,close,debug,regime_trend,regime_agitation"
        old = raw[w].splitlines()
        assert all(l.startswith(o + ",") for l, o in zip(lines[1:], old[1:]))          # the engine's text unchanged
        got = pd.read_csv(rec / "AUSD" / w / "bars.csv.gz")
        assert got.regime_trend.tolist() == want.trend.iloc[list(idx)].tolist()
        assert got.regime_agitation.tolist() == want.agitation.iloc[list(idx)].tolist()
    assert R.write_columns(rec, "1d", None, data) == (0, 0)                             # written once


def test_a_reader_reads_the_columns_and_an_older_record_gets_them_from_step_4_s_calculation(tmp_path):
    data = tmp_path / "data"; data.mkdir()
    close = price_file(data, "AUSD")
    bars = pd.DataFrame({"timestamp": close.index[500:510].strftime("%Y-%m-%d"), "regime_trend": "rising",
                         "regime_agitation": "calm"})
    assert R.with_columns(bars, "AUSD", tmp_path, data) is bars                         # the record's own: read as is
    old = bars.drop(columns=["regime_trend", "regime_agitation"])
    got = R.with_columns(old, "AUSD", tmp_path, data)                                   # made before the contract
    want = R.coin_regime(close).iloc[500:510]
    assert got.regime_trend.tolist() == want.trend.tolist() and got.regime_agitation.tolist() == want.agitation.tolist()
    assert R.in_regime(got, "rising").tolist() == (want.trend == "rising").tolist()
    (tmp_path / "run.md").write_text("- Data: A as AUSD; 1d bars; fold A\n" + R.METHOD_LINE + R.method_text() + "\n")
    assert R.record_bar(tmp_path) == "1d" and R.record_method(tmp_path) == R.standard_method()


def test_an_existing_record_gets_the_same_columns_and_its_method_line(tmp_path):
    """The one writer (write_record) on a record already on disk: the columns, and run.md's method line after its data
    line; run twice, nothing more."""
    data = tmp_path / "data"; data.mkdir()
    close = price_file(data, "AUSD")
    rec = tmp_path / "rec"; d = rec / "AUSD" / "w1"; d.mkdir(parents=True)
    (d / "bars.csv.gz").write_bytes(gzip.compress("".join(["timestamp,close\n"] + [f"{close.index[i]:%Y-%m-%d},1\n" for i in range(480, 500)]).encode()))
    (rec / "run.md").write_text("# Backtest of x\n\n- Plan: `nowhere.md`\n- Data: A as AUSD; 1d bars; fold A\n- Venue: v\n")
    assert R.write_record(rec, data=data) == (20, 0)
    assert R.write_record(rec, data=data) == (0, 0)
    lines = (rec / "run.md").read_text().splitlines()
    assert lines[4] == R.METHOD_LINE.strip() + " " + R.method_text() and lines.count(lines[4]) == 1
    assert R.record_method(rec) == R.standard_method()
    got = pd.read_csv(d / "bars.csv.gz")
    assert got.regime_trend.tolist() == R.coin_regime(close).trend.iloc[480:500].tolist()


def test_a_config_is_of_the_regime_in_force_only_when_it_holds_what_the_method_builds():
    """common/regime.md, "A result of the regime in force": step 3's own build passes; the market profile's config (the
    old rule: profile_* components, 60-day return) and another method's settings do not; a config with no regime
    detector does not act in a regime."""
    import copy, importlib.util
    spec = importlib.util.spec_from_file_location("mtp", Path(__file__).resolve().parents[1] / "03_test_plan/helper/make_test_plan.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    cfg = {"strategies": {"regimes": {"trending": {"components": []}}}}
    for name, bar in (("rising calm", "1d"), ("choppy", "1d"), ("agitated", "1h"), ("falling agitated", "4h")):
        built = m.add_regime(copy.deepcopy(cfg), name, bar)
        assert R.built_for(built, name, R.per_day(bar))
        assert not R.built_for(cfg, name, R.per_day(bar))                     # no regime detector
    old = {"regime_detector": {"components": [
        {"id": "profile_trend", "class": "strategies.strategy_components.PriceEvolutionComponent", "params": {"period": 60, "scaling_factor": 1.0}}],
        "vetoes": [{"id": "profile_trend", "transforms": [{"op": "identity"}], "rules": [{"op": "lte", "value": 10}], "result": "chop"}]}}
    assert not R.built_for(old, "rising", 1)                                  # the market profile's rule
    other = {"name": "standard", "settings": {"trend": {"mean": 100, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}}
    built = m.add_regime(copy.deepcopy(cfg), "rising calm", "1d", other)
    assert R.built_for(built, "rising calm", 1, other) and not R.built_for(built, "rising calm", 1)   # another method's settings
    assert R.veto_rules("rising calm", 1) == [("regime_trend", "lt", 20), ("regime_agitation", "gt", -20)]


def test_a_plan_made_under_the_old_state_is_read_by_the_method_in_force(tmp_path):
    """A plan marked `regime-method: old-state (...)` (common/regime.md, "A plan made under the old state"): the line
    is read, and the coin's regime on its record is the method in force's."""
    assert R.declared_method(R.OLD_STATE_LINE) == R.standard_method()
    plan = tmp_path / "plans" / "p.md"
    plan.parent.mkdir()
    plan.write_text(f"---\nidea: x\n{R.METHOD_FIELD}: {R.OLD_STATE_LINE}\n---\nRegime: falling agitated\n")
    rec = tmp_path / "rec"
    rec.mkdir()
    (rec / "run.md").write_text("# Backtest\n\n- Plan: `../plans/p.md`\n")
    assert R.plan_method(rec) == R.standard_method()


# A label's later verdict (common/regime.md): the diagnostic of "regime or strategy", read after the fact only.
def test_a_label_held_when_the_rule_gives_the_same_state_at_the_end_of_its_confirmation_length():
    """Hand-made states, hold 20 (the standard method): a bar's label is held when the state 19 bars later is the same,
    late when another (an agitation still unsettled then included), undetermined when unknown or past the last bar."""
    trend = ["unknown"] * 5 + ["rising"] * 40 + ["choppy"] * 30 + ["falling"] * 25
    agit = ["unknown"] * 5 + ["calm"] * 50 + ["unknown"] * 10 + ["agitated"] * 35
    st = pd.DataFrame({"trend": trend, "agitation": agit})
    v = R.hindsight_verdicts(st)
    assert list(v.columns) == ["hindsight_trend", "hindsight_agitation", "hindsight_regime"]
    t = v.hindsight_trend
    assert (t[:5] == R.UNDETERMINED).all()                                  # an unknown label is not judged
    assert (t[5:26] == R.HELD).all() and (t[26:45] == R.LATE).all()         # rising until bar 44: bars 26 to 44 are late
    assert (t[45:56] == R.HELD).all() and (t[56:75] == R.LATE).all()        # choppy until bar 74
    assert (t[75:81] == R.HELD).all() and (t[81:] == R.UNDETERMINED).all()  # the last 19 bars: no bar that far
    a = v.hindsight_agitation
    assert (a[5:36] == R.HELD).all() and (a[36:55] == R.LATE).all()        # calm, then unsettled: late
    r = v.hindsight_regime
    assert (r[(t == R.LATE) | (a == R.LATE)] == R.LATE).all()
    assert (r[(t == R.HELD) & (a == R.HELD)] == R.HELD).all()
    assert (r[(t != R.LATE) & (a != R.LATE) & ((t == R.UNDETERMINED) | (a == R.UNDETERMINED))] == R.UNDETERMINED).all()
    st.columns = list(R.COLUMNS.values())                                  # the record's columns: the same verdicts
    assert R.hindsight_verdicts(st).equals(v)


def test_the_later_verdict_reads_no_close_after_the_record_s_last_bar(tmp_path):
    """hindsight_at: on the record's states, cut at its last bar: the later verdicts before the cut are those of the
    states cut there, whatever the price file holds after it; the bars within 19 of the cut are undetermined."""
    data = tmp_path / "data"; data.mkdir()
    close = price_file(data, "AUSD", n=900)
    rec = tmp_path / "rec"; rec.mkdir()
    (rec / "run.md").write_text("- Data: A as AUSD; 1d bars; fold A\n")
    end = close.index[700]
    bars = pd.DataFrame({"timestamp": close.index[600:701].strftime("%Y-%m-%d")})
    got = R.hindsight_at(bars, "AUSD", rec, end, data)
    cut = R.hindsight_verdicts(R.coin_regime(close.iloc[:701]))
    assert got.reset_index(drop=True).equals(cut.iloc[600:701].reset_index(drop=True))
    assert (got.iloc[-19:] == R.UNDETERMINED).all().all() and (got.iloc[:-19] != R.UNDETERMINED).any().any()
    full = R.hindsight_verdicts(R.coin_regime(close))                       # with the later closes: differs at the end
    assert not full.iloc[682:701].reset_index(drop=True).equals(got.iloc[-19:].reset_index(drop=True))


def test_no_step_3_to_6_code_nor_the_engine_reads_the_later_verdict():
    """The contract's rule 4 (common/regime.md): the later verdict reads later closes; it is read after the fact only,
    never by steps 3 to 6 (their helpers, prompts included; step 3's config builder), the engine or its wrapper
    (trading-bot/, its price data left out)."""
    steps = Path(__file__).resolve().parents[1]
    bot = steps.parents[1] / "trading-bot"
    files = [f for d in ("03_test_plan", "04_backtest", "05_verification", "06_profitability")
             for f in (steps / d / "helper").rglob("*") if f.suffix in (".py", ".md", ".yaml", ".json")]
    files += [f for f in bot.rglob("*.py") if "local_data" not in f.parts]
    assert any(f.name == "make_test_plan.py" for f in files) and any(f.name == "run_protocol.py" for f in files)
    import re
    names = re.compile(r"hindsight_|regime_or_strategy|\bHINDSIGHT\b(?=[\[.,)\]])")   # its names; not the word in prose
    bad = [str(f) for f in files if names.search(f.read_text(errors="ignore"))]
    assert bad == []
