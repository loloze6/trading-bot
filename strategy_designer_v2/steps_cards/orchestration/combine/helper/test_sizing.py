"""Tests of the sizing factors (common/sizing.md, topic 66) on hand-made returns."""
import math, sys
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sizing as sz  # noqa: E402


def books(seed=1, days=400):
    rng = np.random.default_rng(seed)
    idx = pd.MultiIndex.from_product([pd.date_range("2020-01-01", periods=days), ["AAAUSD", "BBBUSD"]], names=["day", "coin"])
    R = pd.DataFrame({"k1": rng.normal(0, 0.01, len(idx)), "k2": rng.normal(0, 0.02, len(idx))}, index=idx)
    P = pd.DataFrame({"k1": np.where(rng.random(len(idx)) < 0.5, 0.6, 0.0), "k2": 0.4}, index=idx)
    R.loc[P.k1 == 0, "k1"] = 0.0                                 # a flat strategy earns nothing
    return R, P, pd.Series({"k1": 0.5, "k2": 0.25})


def test_each_factor_is_its_formula():
    R, P, w = books()
    f = sz.factors(R, P, w, accepted_fall=0.4, reference=0.01)
    ret = (R * w).sum(axis=1)
    for c in ("AAAUSD", "BBBUSD"):
        r = ret.xs(c, level="coin")                               # every day active here (k2 always holds)
        assert math.isclose(f["coin_factor"][c], round(0.01 / r.std(), 4))
    scaled = ret * pd.Series(f["coin_factor"]).reindex(ret.index.get_level_values("coin")).to_numpy()
    day = scaled.groupby(level="day").mean()
    assert math.isclose(f["correlation_factor"], round(scaled.groupby(level="coin").std().mean() / day.std(), 4), rel_tol=1e-3)
    assert math.isclose(f["max_drawdown_factor"], round(0.4 / (2 * f["worst_fall_at_the_factors"]), 4), rel_tol=1e-3)
    assert f["measured_on"] == "active days" and f["coins_without_record"] == []


def test_a_coin_without_record_takes_the_median_and_flat_days_are_not_counted():
    R, P, w = books()
    f = sz.factors(R, P, w, coins=["AAAUSD", "BBBUSD", "NEWUSD"], reference=0.01)
    assert f["coins_without_record"] == ["NEWUSD"]
    assert f["coin_factor"]["NEWUSD"] == f["default_coin_factor"]
    P2 = P.copy(); P2[:] = 0.0                                    # nobody holds: no active day, no factor measured
    P2.loc[(slice(None), "AAAUSD"), :] = P.loc[(slice(None), "AAAUSD"), :]
    f2 = sz.factors(R, P2, w, reference=0.01)
    assert f2["coin_factor"]["BBBUSD"] == f2["default_coin_factor"]


def test_the_accepted_fall_scales_only_the_max_drawdown_factor():
    R, P, w = books()
    a, b = sz.factors(R, P, w, accepted_fall=0.4), sz.factors(R, P, w, accepted_fall=0.2)
    assert a["coin_factor"] == b["coin_factor"] and a["correlation_factor"] == b["correlation_factor"]
    assert math.isclose(a["max_drawdown_factor"], 2 * b["max_drawdown_factor"], rel_tol=1e-3)
