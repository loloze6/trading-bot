"""Tests of step 3's code rules: the sizing block and the holding period every config gets, and the windows of a
period."""
import math
import pytest
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3] / "trading-bot"))
import make_test_plan as m  # noqa: E402
from strategies.registry import sizing_block_errors  # noqa: E402


def test_sizing_is_60_days_and_2_percent_a_day_on_any_bar_size():
    for bar, window in (("1d", 60), ("4h", 360), ("1h", 1440)):
        s = m.add_sizing({"strategies": {"regimes": {}}}, bar)["strategies"]["sizing"]
        assert s["window"] == window and s["periods_per_year"] == 365 * m.bars_per_day(bar)
        assert math.isclose(s["target_annual_vol"], 0.02 * math.sqrt(365), rel_tol=1e-5)
        assert s["kind"] == "vol_target" and s["max_allocation"] == 2
        assert sizing_block_errors(s) == []


def test_sizing_overwrites_a_block_the_model_wrote():
    cfg = {"strategies": {"regimes": {}, "sizing": {"kind": "vol_target", "window": 5, "target_annual_vol": 9,
                                                    "periods_per_year": 365}}}
    assert m.add_sizing(cfg, "1d")["strategies"]["sizing"]["window"] == 60


def test_the_holding_period_is_the_plan_s_horizon():
    assert m.add_holding({"strategies": {"regimes": {}}}, "24 bars")["strategies"]["min_holding_bars"] == 24
    cfg = {"strategies": {"regimes": {}, "min_holding_bars": 3}}                 # the model's value is replaced
    assert m.add_holding(cfg, "72")["strategies"]["min_holding_bars"] == 72
    for bad in ("", "about a day", "0 bars"):
        try:
            m.add_holding({"strategies": {}}, bad)
            assert False, bad
        except ValueError:
            pass


def test_the_prompt_has_no_placeholder_left():
    """The prompt sent: its {{DATA_PROVIDED}} is rendered from common/data_available.md (2026-12-21)."""
    assert "{{" not in m.system_prompt()


def test_the_brief_side_is_enforced_by_code_on_every_component():
    """Operator, 2026-11-22: a short-only brief's book never goes long (each component capped at 0 from above), a long-only
    brief's never goes short; any other side adds nothing; applying it twice adds one cap."""
    import copy
    cfg = {"strategies": {"regimes": {"unknown": {"components": [
        {"id": "a", "class": "X", "transforms": [{"op": "standardise", "params": {"window": 60, "min_periods": 20}}]},
        {"id": "b", "class": "Y"}]}, "trending": None}}}
    short = m.add_side(m.add_side(copy.deepcopy(cfg), "short only"), "short only")
    for c in short["strategies"]["regimes"]["unknown"]["components"]:
        assert c["transforms"][-1] == {"op": "clip", "params": {"max": 0}} and sum(t["op"] == "clip" for t in c["transforms"]) == 1
    long_ = m.add_side(copy.deepcopy(cfg), "long only")
    assert all(c["transforms"][-1] == {"op": "clip", "params": {"min": 0}} for c in long_["strategies"]["regimes"]["unknown"]["components"])
    assert m.add_side(copy.deepcopy(cfg), "long and short") == cfg and m.add_side(copy.deepcopy(cfg), None) == cfg
    assert m.brief_side("---\nbar: 1d\nside: short only\n---\nA theory.") == "short only"
    assert m.brief_side("---\n---\nA theory.") is None


def test_the_idea_s_regime_is_built_by_code_and_holds_nothing_outside_it():
    """B23: an idea naming a regime gets it as vetoes to a flat regime slot, with the rule's settings in bars; run by
    the engine's own detector on made-up closes, a bar is in the idea's regime exactly when the shared calculation
    (common/regime.py) puts it there (common/regime.md)."""
    import copy
    import numpy as np, pandas as pd
    import regime as R
    from strategies.regime_engine import ConfigDrivenRegimeEngine
    cfg = {"regime_detector": {"mode": "threshold_rules", "components": [], "rules": [], "default_regime": "unknown"},
           "strategies": {"regimes": {"unknown": {"components": [{"id": "a", "class": "X"}]},
                                      "trending": None, "mean_reversion": None, "chop": None}}}
    assert m.add_regime(copy.deepcopy(cfg), None, "1d") == cfg and m.add_regime(copy.deepcopy(cfg), "none", "1d") == cfg
    hourly = m.add_regime(copy.deepcopy(cfg), "rising calm", "1h")["regime_detector"]
    assert hourly["components"][0]["params"] == {"period": 4800, "max_bars": 480}
    assert hourly["components"][1]["params"] == {"vol_period": 2160, "lookback_period": 8760, "max_bars": 480}
    trend_only = m.add_regime(copy.deepcopy(cfg), "choppy", "1d")["regime_detector"]     # one element: that element only
    assert [c["id"] for c in trend_only["components"]] == ["regime_trend"] and len(trend_only["vetoes"]) == 2
    rng = np.random.default_rng(7)
    rets = np.concatenate([rng.normal(0.004, 0.01, 300), rng.normal(-0.004, 0.05, 300), rng.normal(0, 0.02, 300),
                           rng.normal(0.003, 0.03, 200)])
    close = pd.Series(100 * np.cumprod(1 + rets))
    states = R.coin_regime(close)
    seen = set()
    for name in ("rising calm", "falling agitated", "choppy agitated", "choppy calm", "choppy", "agitated"):
        rd = m.add_regime(copy.deepcopy(cfg), name, "1d")["regime_detector"]
        assert all(v["result"] == "chop" for v in rd["vetoes"])
        eng = ConfigDrivenRegimeEngine(rd)
        want = R.in_regime(states, name)
        for t in range(R.history_bars(name) - 1, len(close)):
            eng.update(pd.DataFrame({"close": close[:t + 1].values}))
            regime, _ = eng.classify()
            assert (regime.value == "unknown") == bool(want.iloc[t]), (name, t, states.iloc[t].to_dict(), regime)
            seen.add(bool(want.iloc[t]))
    assert seen == {True, False}
    full = {"strategies": {"regimes": {r: {"components": []} for r in ("unknown", "trending", "mean_reversion", "chop")}}}
    with pytest.raises(ValueError):
        m.add_regime(full, "rising calm", "1d")


def test_the_plan_declares_the_regime_method_once():
    """common/regime.md, the regime's contract, rule 1: every plan's header names the method; its settings build the
    regime's components."""
    import copy
    assert "f\"{R.METHOD_FIELD}: {R.method_text(METHOD)}\\n\"" in Path(m.__file__).read_text()
    assert m.METHOD == m.R.standard_method()
    cfg = {"regime_detector": {"mode": "threshold_rules", "components": [], "rules": [], "default_regime": "unknown"},
           "strategies": {"regimes": {"unknown": {"components": [{"id": "a", "class": "X"}]},
                                      "trending": None, "mean_reversion": None, "chop": None}}}
    other = {"name": "standard", "settings": {"trend": {"mean": 100, "hold": 10}, "agitation": dict(m.R.AGITATION_DAYS)}}
    c = m.add_regime(copy.deepcopy(cfg), "rising", "1d", other)["regime_detector"]
    assert c["components"][0]["params"] == {"period": 100, "max_bars": 10} and c["vetoes"][0]["rules"] == [{"op": "lt", "value": 10}]
