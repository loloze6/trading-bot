"""RSIPullbackComponent reads a stated window (fix 2026-12-04): its RSI is Wilder's over the last
10 x period closes + 1, so its value is the same whatever extra history precedes that window, and it is
ready and required at that window (stable_bars covers it)."""
import math

import numpy as np
import pandas as pd

from strategies.strategy_components import RSIPullbackComponent


def _closes(n, seed=7):
    r = np.random.default_rng(seed).normal(0, 0.02, n)
    return pd.DataFrame({"close": 100 * np.exp(np.cumsum(r))})


def test_value_depends_only_on_its_window():
    df = _closes(400)
    vals = {}
    for extra in (0, 50, 300):           # the same last 51 closes, with 0, 50 or 300 closes before them
        c = RSIPullbackComponent(parameters={"period": 5})
        c.update(df.iloc[len(df) - 51 - extra:])
        vals[extra] = c.raw_value()
    assert not math.isnan(vals[0])
    assert vals[0] == vals[50] == vals[300]


def test_ready_and_required_at_the_window():
    c = RSIPullbackComponent(parameters={"period": 14})
    assert c.get_required_periods() == 141
    c.update(_closes(140))
    assert not c.is_ready()
    c.update(_closes(141))
    assert c.is_ready()
