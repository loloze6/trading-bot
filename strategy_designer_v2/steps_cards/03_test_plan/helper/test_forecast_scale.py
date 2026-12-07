"""Tests of step 3's measured forecast scale (forecast_scale.py; the card, "The forecast's scale")."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import forecast_scale as F  # noqa: E402

PLAN_074 = HERE.parent / "night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d_config.json"


def comp(cid, *after, target=None, cap=None):
    p = {"window": 60, "min_periods": 20}
    if target is not None:
        p["target"] = target
    if cap is not None:
        p["cap"] = cap
    return {"id": cid, "class": "x", "weight": 1.0, "transforms": [{"op": "standardise", "params": p}, *after]}


def cfg(*components):
    return {"regime_detector": {}, "strategies": {"regimes": {"trending": {"components": list(components)},
                                                              "unknown": None}}}


def test_power_is_the_product_of_the_signed_power_exponents_after_standardise():
    cube = {"op": "signed_power", "params": {"exponent": 3, "pivot": 20}}
    assert F.power(comp("a")) == 1.0
    assert F.power(comp("a", {"op": "negate"}, cube)) == 3.0
    assert F.power(comp("a", cube, {"op": "signed_power", "params": {"exponent": 2}})) == 6.0


def test_targets_scale_every_component_by_k_and_keep_the_plan_s_cap():
    cube = {"op": "signed_power", "params": {"exponent": 3, "pivot": 20}}
    out = F.with_targets(cfg(comp("lin", target=2.5), comp("cub", cube, cap=40)), 8.0)
    cs = {c["id"]: c["transforms"][0]["params"] for c in F.strategy_components(out)}
    assert cs["lin"]["target"] == 80.0               # 10 x 8: the plan's guessed 2.5 is not kept
    assert cs["cub"]["target"] == pytest.approx(20.0)  # 10 x 8 ** (1/3): a cube of it moves the value by 8
    assert cs["cub"]["cap"] == 40 and "cap" not in cs["lin"]


def test_the_measuring_config_drops_the_target_and_lifts_the_cap():
    m = F.measuring_config(cfg(comp("a", target=1, cap=20)))
    p = next(F.strategy_components(m))["transforms"][0]["params"]
    assert "target" not in p and p["cap"] == F.OUT_OF_REACH
    with pytest.raises(ValueError):
        F.measuring_config(cfg({"id": "b", "transforms": [{"op": "identity"}]}))


def test_k_brings_the_capped_average_to_10():
    assert F.solve([5.0, 5.0]) == pytest.approx(2.0)
    a = np.array([1.0, 2.0, 50.0])                   # one reading far above the others
    k = F.solve(a)
    assert np.minimum(20, k * a).mean() == pytest.approx(10.0)
    assert F.solve([]) is None and F.solve([0.0]) is None


def test_on_real_data_the_measured_targets_give_an_average_of_10_on_the_bars_that_speak():
    """074-01's plan (two components, short only, a regime) on BTC, fold A: once measured, its forecast before any cap
    is k times the forecast at target 10, and capped at 20 it averages 10 on the bars it speaks."""
    plan = json.loads(PLAN_074.read_text())
    res, out = F.measure(plan, "BTC", "1d", "fold A")
    k = res["k"]
    assert res["speaking_bars"] > 20 and k is not None and not res["not_measured"]
    w = F.fold_windows("fold A")
    before = np.array(F.speaking_sizes(F.measuring_config(plan), "BTC", "1d", w)[0])
    lifted = F.measuring_config(out)                  # the measured targets, the cap out of reach
    for c, c2 in zip(F.strategy_components(lifted), F.strategy_components(out)):
        c["transforms"][0]["params"]["target"] = c2["transforms"][0]["params"]["target"]
    after = np.array(F.speaking_sizes(lifted, "BTC", "1d", w)[0])
    assert len(after) == len(before)
    assert after == pytest.approx(k * before, rel=1e-3)
    assert np.minimum(20, after).mean() == pytest.approx(10.0, abs=0.01)


def test_no_bar_after_the_plan_s_folds_is_read(monkeypatch):
    """Every bar the strategy is fed is before the end of the plan's last window (the file holds later bars)."""
    sys.path.insert(0, str(F.BOT))
    from strategies.main_strategy import AdvancedStrategy
    fed = []
    real = AdvancedStrategy.update

    def spy(self, bar):
        fed.append(bar["timestamp"].iloc[-1])
        return real(self, bar)
    monkeypatch.setattr(AdvancedStrategy, "update", spy)
    w = F.fold_windows("fold A")
    sizes, why = F.speaking_sizes(F.measuring_config(json.loads(PLAN_074.read_text())), "BTC", "1d", w)
    assert why is None and len(sizes) > 0
    last = max(e for _, e in w)
    data = F.pd.read_csv(F.DATA / "kraken_BTCUSD_1d.csv", usecols=["timestamp"])
    assert (F.pd.to_datetime(data.timestamp, format="ISO8601") >= last).any()   # later bars exist in the file
    assert max(fed) < last                                                       # none of them was fed
