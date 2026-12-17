"""The bar-by-bar attach of a pre-merged feed (DataManager._attach_aux_columns, backtest) reads the feed's sorted rows
once and looks each bar up by position (_asof_lookup_with_causality_guard, 2026-12-17: the merge re-sorted the whole
feed on every bar). It must give exactly what _merge_asof_with_causality_guard gives: the same frame (values, NaN,
order, index, dtypes) and the same refusal, on any feed and any bars."""
import numpy as np
import pandas as pd

from data.data_manager import (AuxFeedCausalityError, _asof_lookup_with_causality_guard,
                               _merge_asof_with_causality_guard)


def _one(rng):
    hours = np.sort(rng.choice(np.arange(0, 200), size=rng.integers(1, 40), replace=False))
    src = pd.DataFrame({"timestamp": pd.to_datetime(hours, unit="h")})
    src["x"] = np.where(rng.random(len(src)) < 0.2, np.nan, rng.normal(size=len(src)))
    bar_hours = np.sort(rng.choice(np.arange(-5, 220), size=rng.integers(1, 5), replace=False))
    bars = pd.DataFrame({"timestamp": pd.to_datetime(bar_hours, unit="h"), "close": 1.0})
    return src, bars, float(rng.choice([0, 3600, 7200])), int(rng.choice([3600, 7200]))


def _run(f, *args):
    try:
        return f(*args), None
    except AuxFeedCausalityError as e:
        return None, str(e)


def test_the_lookup_gives_the_merge_s_frame_and_refusal_on_random_feeds():
    rng = np.random.default_rng(20261217)
    joined = refused = 0
    for _ in range(400):
        src, bars, window, interval = _one(rng)
        a, ea = _run(_merge_asof_with_causality_guard, bars, src, "x", window, interval, "x")
        s = src.sort_values("timestamp")
        b, eb = _run(_asof_lookup_with_causality_guard, bars, s["timestamp"].to_numpy(dtype="datetime64[ns]"),
                     s["x"].to_numpy(dtype=np.float64), "x", window, interval, "x")
        assert ea == eb
        if ea is None:
            pd.testing.assert_frame_equal(a, b)
            joined += 1
        else:
            refused += 1
    assert joined > 300 and refused > 0
