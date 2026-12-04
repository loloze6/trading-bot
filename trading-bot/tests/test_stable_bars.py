"""Topic 62 (2026-12-04): AdvancedStrategy.stable_bars, the bars after which every value is final, and the wrapper's
warm-up loaded in bars (core/launcher.py, _warmup_fetch_start)."""
import json

import numpy as np
import pandas as pd
import pytest

from core.launcher import _warmup_fetch_start
from data.coverage import DataNotFetched
from strategies.main_strategy import AdvancedStrategy
from strategies.registry import history_op_values_read

DETECTOR = {"mode": "threshold_rules", "components": [], "rules": [], "default_regime": "unknown"}


def config(tmp_path, transforms, period=10):
    cfg = {"regime_detector": DETECTOR, "strategies": {"regimes": {
        "unknown": {"components": [{"id": "r", "class": "strategies.strategy_components.PriceEvolutionComponent",
                                    "params": {"period": period}, "weight": 1.0, "transforms": transforms}]},
        "trending": None, "mean_reversion": None, "chop": None}}}
    p = tmp_path / "cfg.json"
    p.write_text(json.dumps(cfg))
    return str(p)


def strategy(path):
    return AdvancedStrategy(config_path=path, candle_interval_seconds=86400)


STD = {"op": "standardise", "params": {"window": 60, "min_periods": 20}}


def test_values_read_by_the_history_ops():
    assert history_op_values_read({"transforms": [STD, {"op": "clip", "params": {}}]}, 500) == 61   # window + 1
    assert history_op_values_read({"transforms": [{"op": "zscore", "params": {}}]}, 80) == 80       # the whole deque
    assert history_op_values_read({"transforms": [STD]}, 40) == 40                                  # never more than held
    assert history_op_values_read({"transforms": [{"op": "clip", "params": {}}]}, 80) == 1          # no history op


def test_stable_bars_counts_the_standardise_window_and_the_readiness_guard(tmp_path):
    s = strategy(config(tmp_path, [STD]))
    periods = s.strategy_engine._components["unknown"]["r"].get_required_periods()
    assert s.required_bars == max(periods + 21 - 1, 24)       # ready: min_periods + 1 history values
    assert s.stable_bars == periods + 61 - 1                    # final: window + 1 history values
    plain = strategy(config(tmp_path, [], period=40))           # no history op: the forecast waits for 2 values
    p2 = plain.strategy_engine._components["unknown"]["r"].get_required_periods()
    assert plain.stable_bars == max(plain.required_bars, p2 + 1)


def feed(path, df):
    s, out = strategy(path), []
    for i in range(len(df)):
        s.update(df.iloc[i:i + 1])
        o = s.generate_signals()
        out.append(None if o.regime == "NOT_READY" else round(float(o.forecast), 12))
    return out


def test_fed_stable_bars_the_values_equal_the_whole_history(tmp_path):
    rng = np.random.default_rng(7)
    close = 100 * np.exp(np.cumsum(rng.normal(0, 0.02, 400)))
    df = pd.DataFrame({"open": close, "high": close * 1.01, "low": close * 0.99, "close": close, "volume": 1.0},
                      index=pd.date_range("2020-01-01", periods=400, freq="D"))
    path = config(tmp_path, [STD])
    s = strategy(path)
    full = feed(path, df)
    start = 300
    for k, same in ((s.stable_bars, True), (s.required_bars, False)):
        part = feed(path, df.iloc[start - k:])[k:]
        assert part[0] is not None                       # ready at the window's first bar either way
        assert (part == full[start:]) is same            # final only with stable_bars loaded


class Files:
    """A data manager reading a daily file with a hole: the days in `days`, coverage from its first day."""
    def __init__(self, days):
        self.days = pd.to_datetime(days)

    def fetch_historical_data(self, symbol, start, end, exchange="kraken"):
        if pd.Timestamp(start) < self.days[0]:
            raise DataNotFetched("before the coverage")
        keep = self.days[(self.days >= pd.Timestamp(start)) & (self.days <= pd.Timestamp(end))]
        return pd.DataFrame({"timestamp": keep})


def test_the_warm_up_is_loaded_in_bars_past_a_hole():
    days = [d for d in pd.date_range("2020-01-01", "2020-12-31") if not pd.Timestamp("2020-11-10") <= d <= pd.Timestamp("2020-11-14")]
    f = Files(days)
    assert _warmup_fetch_start(f, "X", "kraken", "2020-10-01", 30, 86400) == "2020-09-01"      # no hole: 30 days
    assert _warmup_fetch_start(f, "X", "kraken", "2020-12-01", 30, 86400) == "2020-10-27"      # 5 days missing: 5 more
    assert _warmup_fetch_start(f, "X", "kraken", "2020-01-20", 30, 86400) == "2019-12-21"      # no earlier day: unchanged


def test_the_reach_back_crosses_a_hole_longer_than_the_bars_missing():
    days = [d for d in pd.date_range("2020-01-01", "2020-12-31") if not pd.Timestamp("2020-06-01") <= d <= pd.Timestamp("2020-06-30")]
    f = Files(days)
    # 2 bars short at 2020-07-01 - 2 days, which lies inside the 30-day hole: the step doubles until it crosses it
    got = _warmup_fetch_start(f, "X", "kraken", "2020-08-01", 33, 86400)
    n = len([d for d in days if pd.Timestamp(got) <= d < pd.Timestamp("2020-08-01")])
    assert n >= 33 and pd.Timestamp(got) < pd.Timestamp("2020-06-01")
