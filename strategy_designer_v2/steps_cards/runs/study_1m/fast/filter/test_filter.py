"""VENV_PYTHON -m pytest -q filter/test_filter.py  : nothing later changes a size before it; a bet is what bets.py says; size 1 gives the bot back; the daily lines one day late are the positions one day later."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
sys.path.insert(0, str(Path(__file__).resolve().parent)); import bets as B, filter as F
CUT = pd.Timestamp("2022-05-20")
@pytest.fixture(scope="module")
def d(): return F.data()
@pytest.mark.parametrize("v", ["table", "linear"])
def test_later_days_change_nothing_before(d, v):
    x, b, C = d; q, m = F.Q, {}; rng = np.random.default_rng(1)      # `held` of the day after CUT is the position at CUT's close: known, so left as it is
    try:
        F.Q = pd.date_range("2021-10-01", "2022-07-01", freq="QS")
        for k in "ab":
            X, D = x.copy(), C.copy()
            if k == "b": z = (X.day > CUT).to_numpy(); X.loc[z, "gross"] = rng.normal(0, .05, z.sum()); X.loc[z, "turn"] *= 2; X.loc[(X.day > CUT + pd.Timedelta("1D")).to_numpy(), "held"] *= 1.5; X.loc[z, "fund"] = .01; D[D.index > CUT] *= rng.uniform(.5, 2, D[D.index > CUT].shape)
            X, bb = B.bets(X.drop(columns="bet")); bb["y"] = F.target(bb); bb = bb.assign(k=bb.strategy + bb.coin + bb.start.astype(str)); s = F.sizes(v, bb, F.known_things(X, bb, D), bb.y)[0]; m[k] = pd.Series(s.to_numpy(), bb.k)[(bb.known <= CUT).to_numpy()]
    finally: F.Q = q
    pd.testing.assert_series_equal(m["a"], m["b"]); assert (m["a"] != 1).sum() > 3000
def test_a_bet_and_size_one(d):
    x = pd.DataFrame({"strategy": "s", "coin": "c", "window": 1, "bar": "1d", "w": 1., "day": pd.date_range("2020-01-01", periods=7), "held": [0, 1, 1, 0, 0, 0, 1.], "turn": [1, 0, 1, 0, 1, 1, 0.], "gross": 0., "fund": 0.}); y, b = B.bets(x); assert list(y.bet) == [0, 0, 0, -1, 1, 2, 2] and list(b.days) == [3, 1, 2]
    x, b, C = d; assert np.allclose(F.daily(x, pd.Series(1., b.index)), F.daily(x, None))
def test_late(d):
    x, b, C = d; q = x[x.bar == "1d"]; r = C.ffill(limit=3).pct_change(fill_method=None).stack().reindex(pd.MultiIndex.from_arrays([q.day, q.coin])).to_numpy(); k = np.isfinite(r) & (q.held.abs() > .01).to_numpy() & (q.turn < 1e-6).to_numpy(); assert k.sum() > 3000 and np.corrcoef(q.gross[k], (q.held * r)[k])[0, 1] > .97
    y = F.late(x, C); i = y[(y.bar == "1d")].index[1000:3000]; j = i[(x.window[i].to_numpy() == x.window[i - 1].to_numpy()) & (x.coin[i].to_numpy() == x.coin[i - 1].to_numpy()) & (x.strategy[i].to_numpy() == x.strategy[i - 1].to_numpy())]; assert np.allclose(y.held[j], x.held[j - 1])
