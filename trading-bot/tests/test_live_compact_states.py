"""The memory repair (live/compact_states.py, Fed.drop_fed): the same rows and the same record file, less memory."""
import datetime
import random

import numpy as np
import pandas as pd

from execution.portfolio_info import PortfolioStateTracker
from live.compact_states import BLOCK, CompactStates
from live.portfolio_run import Fed


def _record(tracker, n, balance):
    rng = random.Random(1)
    for k in range(n):
        bar = pd.DataFrame({"timestamp": [pd.Timestamp("2026-01-01") + pd.Timedelta(hours=k)], "close": [rng.random()]})
        extra = {"debug": {"a": np.float64(rng.random()), "b": {"c": None if k % 3 else "x"}}} if k % 2 else {}
        balance["USDT"]["free"] = rng.random()                       # the account's own object, changed at every bar
        tracker.record_state(bar, {}, balances=balance, forecast=rng.random() * 20, **extra)


def test_the_record_file_is_the_same_byte_for_byte(tmp_path):
    for n in (1, BLOCK, BLOCK + 1, BLOCK + 2, 3 * BLOCK + 7):
        files = []
        for name, states in (("plain", []), ("compact", CompactStates())):
            t = PortfolioStateTracker(str(tmp_path / f"{name}{n}"))
            t.states = states
            _record(t, n, {"USDT": {"free": 0.0, "locked": 0.0}})
            last = {"timestamp": t.states[-1]["timestamp"], "close": [9.0]}
            t.record_state(pd.DataFrame(last), {}, replace_if_same_bar=True, closed=True)    # a stop replaces the last row
            assert len(t.states) == n
            files.append(open(t.to_csv("record.csv"), "rb").read())
            assert open(t.to_csv("again.csv"), "rb").read() == files[-1]                     # written every hour
        assert files[0] == files[1]


def test_the_older_rows_are_packed():
    s = CompactStates()
    for k in range(5 * BLOCK):
        s.append({"timestamp": k, "x": float(k)})
    assert len(s) == 5 * BLOCK and len(s._last) <= BLOCK + 1
    assert [r["timestamp"] for r in s] == list(range(5 * BLOCK)) and s[-1]["x"] == 5 * BLOCK - 1


def test_dropping_the_fed_candles_feeds_the_same_ones():
    class Inst:
        def __init__(self):
            self.got = []

        def feed(self, rows, feed_rows=None):
            self.got += list(rows["timestamp"])

    t0 = pd.Timestamp("2026-01-01")
    rows = pd.DataFrame({"timestamp": [t0 + pd.Timedelta(hours=k) for k in range(60)]})
    rows["_end"] = rows["timestamp"] + datetime.timedelta(hours=1)
    got = []
    for drop in (False, True):
        f = Fed.__new__(Fed)
        f.rows, f.k, f.feeds, f.f, f.inst = rows.iloc[:40].copy(), 0, None, 0, Inst()
        for h in [t0 + pd.Timedelta(hours=k) for k in (30, 30, 31, 35, 45, 60)]:
            if h == t0 + pd.Timedelta(hours=45):                     # a cycle adds the new candles, as PaperRun.cycle
                f.rows = pd.concat([f.rows, rows[rows["_end"] > f.rows["_end"].iloc[-1]]], ignore_index=True)
            f.advance(h)
            if drop:
                f.drop_fed()
        got.append(f.inst.got)
    assert got[0] == got[1] == list(rows["timestamp"])
    assert len(f.rows) == 1
