"""Regime or strategy (regime_or_strategy.py) on hand-made records: each coin-day's label is judged at the previous
close by the rule's own later verdict, read no later than the record's last bar; the parts add up to the result; the
one rule of the line (the regime's, the strategy's, both, none beyond noise)."""
import gzip
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import regime_or_strategy as RS  # noqa: E402
R = RS.R


def record(tmp_path, monkeypatch, n=900, last=800):
    """A coin whose price file runs to day n, a record of it (long every day, two windows) ending at day `last`."""
    data = tmp_path / "data"; data.mkdir()
    days = pd.date_range("2018-01-01", periods=n, freq="D")
    close = pd.Series(100 * np.cumprod(1 + np.random.default_rng(7).normal(0.001, 0.03, n)), index=days)
    pd.DataFrame({"timestamp": days.strftime("%Y-%m-%d"), "close": close.values}).to_csv(data / "kraken_AUSD_1d.csv", index=False)
    rec = tmp_path / "rec"; rec.mkdir()
    idx = list(range(500, 650)) + list(range(650, last + 1))
    b = pd.DataFrame({"coin": "AUSD", "window": ["w1" if i < 650 else "w2" for i in idx],
                      "timestamp": days[idx].strftime("%Y-%m-%dT00:00:00Z"), "position": 1.0,
                      "value": 1000 * close.iloc[idx].to_numpy() / close.iloc[500]})
    with gzip.open(rec / "chart_bars.csv.gz", "wt") as f:
        b.to_csv(f, index=False)
    monkeypatch.setattr(RS.A.bx, "DATA", data)
    return rec, data, close, last


def test_each_coin_day_is_judged_on_its_label_at_the_previous_close(tmp_path, monkeypatch):
    rec, data, close, last = record(tmp_path, monkeypatch)
    c = RS.record_result(rec, data)
    want = R.hindsight_verdicts(R.coin_regime(close.iloc[:last + 1]))      # the record's states, cut at its last bar
    want.index = close.index[:last + 1]
    prev = c.day - pd.Timedelta(days=1)
    for col in R.HINDSIGHT.values():
        assert c[col].tolist() == want[col].reindex(prev).tolist()
    assert (c[c.day > close.index[last - 18]].hindsight_trend == R.UNDETERMINED).all()   # no close after the last bar
    assert abs(100 * c.contribution.sum() - sum(p["net"] for p in RS.parts(c, "trend").values())) < 1e-9


def test_the_split_by_box_and_by_window_adds_up(tmp_path, monkeypatch):
    rec, data, close, last = record(tmp_path, monkeypatch)
    s = RS.summary(RS.record_result(rec, data))
    for el in RS.ELEMENTS:
        net = sum(p["net"] for p in s["elements"][el]["parts"].values())
        assert abs(net - s["net"]) < 1e-9
        for t in ("by_box", "by_window"):
            x = s[t][s[t].element == el]
            assert abs(x.net.sum() - s["net"]) < 1e-9 and x.coin_days.sum() == s["coin_days"]
    assert set(s["by_box"].group) <= {f"{p} long" for p in R.REGIMES}
    assert s["elements"]["trend"]["line"].startswith("Regime or strategy (trend label): net ")
    w2 = RS.summary(RS.record_result(rec, data), [2])
    assert w2["windows"] == [2] and w2["coin_days"] < s["coin_days"]


def test_the_line_s_one_rule():
    """A part loses when its net is under minus two standard errors."""
    def p(late, held):
        return {R.LATE: {"net": late[0], "se": late[1], "coin_days": 10}, R.HELD: {"net": held[0], "se": held[1], "coin_days": 10},
                R.UNDETERMINED: {"net": 0.0, "se": float("nan"), "coin_days": 0}}
    assert RS.reading(p((-22.3, 5.3), (6.7, 8.9))) == "the regime's"
    assert RS.reading(p((22.7, 8.2), (-59.9, 15.7))) == "the strategy's"
    assert RS.reading(p((-10.0, 2.0), (-10.0, 2.0))) == "both the regime's and the strategy's"
    assert RS.reading(p((-4.2, 3.8), (0.5, 4.8))) == "none beyond noise"           # a loss within its noise
    assert RS.reading(p((-4.0, 2.0), (0.0, 1.0))) == "none beyond noise"           # exactly two standard errors: not beyond
    assert RS.reading(p((-1.0, float("nan")), (1.0, 1.0))) == "none beyond noise"  # one day: no standard error
    assert "the loss is the regime's" in RS.line(p((-22.3, 5.3), (6.7, 8.9)))
