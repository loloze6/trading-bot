"""The live portfolio's days, for the reasoning layer (`common/comparison.md`, `common/change.md`): one calculation of the
portfolio's daily return after measured costs, per (coin-day, strategy), with an optional scale per (coin-day,
strategy) and the trading a change of scale causes; the worst fall at the factors (`sizing.md`); the measures and the
deepest falls.

Promoted unchanged (2026-12-09, topic 72) from the measures of 2026-12-09: `Book` from `runs/rise_breaks/rise_breaks.py`
(branch measure-rise-breaks, itself `runs/worst_falls/worst_falls.py`'s), `measures`, `falls`, `depth_in` from
`runs/protect_keep_gain/protect_keep_gain.py`. One change: the portfolio file is a parameter (default: the live one).
Proof: the baseline reproduces `runs/stage5_mock/expected_range.daily.csv.gz` ("after measured costs") and the file's
worst fall at the factors (21.38 %): `test_portfolio_book.py`.

Why this cannot leak: it reads finished records and daily closes; a scale for day d is the caller's, and the caller
states why it is known at day d-1's close.
"""
import json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

COMMON = Path(__file__).resolve().parent
STEPS = COMMON.parent
REPO = STEPS.parents[1]
for _p in (REPO / "live_preparation/coin_choice/helper", COMMON, STEPS / "orchestration/combine/helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

LIVE = REPO / "trading-bot/portfolios/v8_24coins/portfolio.json"
from coins import DATA  # noqa: E402  (the price files of the run's series, common/coins.py)
DAILY = STEPS / "runs/stage5_mock/expected_range.daily.csv.gz"   # the live file's daily return, the reference
SPLIT = pd.Timestamp("2022-01-01")                                # the check half's first day (`data_use.md`)
ACCEPTED = 0.40                                                   # the accepted fall (`leverage.md`)


def short(key):
    """A strategy's short name from its register key: the idea's code, e.g. 001-01.a1.c1."""
    parts = key.split("__", 1)[1].rsplit("_", 1)[0].split(".")
    return ".".join(p.split("_")[0] for p in parts)


class Book:
    """The portfolio's records per (coin-day, strategy): R the record's return, P the position at the previous close,
    T the recorded trade; m each row's multiplier (size x coin scalar x correlation factor); the venue's costs."""

    def __init__(self, account=538.0, portfolio=LIVE):
        import backtest as bt
        import coin_choice
        self.portfolio = Path(portfolio)
        p = json.loads(self.portfolio.read_text())
        self.file = p
        self.coins = [c[:-3] for c in p["coins"]]
        venue = coin_choice.venue_table(STEPS / "runs/coin_choice_replay")
        cd, self.weights = bt.coin_days(p["research_version"], self.coins)
        _, self.rows = bt.version_books(p["research_version"])
        cd = cd[cd.coin.isin([c + "USD" for c in self.coins])]
        self.R = cd.pivot_table(index=["day", "coin"], columns="book", values="ret")
        ix = self.R.index
        self.P = cd.pivot_table(index=["day", "coin"], columns="book", values="prev_pos").reindex(ix).fillna(0)
        self.T = cd.pivot_table(index=["day", "coin"], columns="book", values="turn").reindex(ix).fillna(0)
        coin = ix.get_level_values("coin").str[:-3]
        self.coin = np.asarray(coin)
        cs = p["coin_scaling"]
        mult = {c: p["size"] * cs["coin_scalar"].get(c + "USD", cs["default_scalar"]) * cs["correlation_factor"] for c in self.coins}
        self.m = np.array([mult[c] for c in coin])
        self.engine = np.array([bt.engine_cost(c) for c in coin])
        self.money = account / len(self.coins)
        closes_ = {c: bt.prev_close(c) for c in set(coin)}
        self.unit = pd.Series([closes_[c].get(d, np.nan) * venue[c]["step"] for (d, _), c in zip(ix, coin)], index=ix)
        self.venue = venue

    def ones(self):
        return pd.DataFrame(1.0, index=self.R.index, columns=self.R.columns)

    def prev_scale(self, K):
        """The scale of the same coin's previous calendar day (1 when that day is not in the index)."""
        day = pd.DatetimeIndex(self.R.index.get_level_values("day"))
        coin = self.R.index.get_level_values("coin")
        prev = pd.MultiIndex.from_arrays([day - pd.Timedelta("1D"), coin], names=["day", "coin"])
        return K.reindex(prev).fillna(1.0).set_axis(self.R.index)

    def coin_days(self):
        """What a test that decided keeps of it (04_backtest/card.md, "A complete record"): one row per day and coin,
        the version at its size: its gain as the records gave it (`gain`), its position at the previous close
        (`position`) and the share it traded (`traded`), 6 decimals."""
        w = pd.Series(self.weights).reindex(self.R.columns).fillna(0.0)
        have = self.R.notna()
        out = pd.DataFrame({n: (x * w).where(have, 0.0).sum(axis=1) * self.m
                            for n, x in (("gain", self.R.fillna(0.0)), ("position", self.P), ("traded", self.T))})
        return out[(have & (w > 0)).any(axis=1)].round(6)

    def daily(self, w=None, K=None):
        """The portfolio's daily return after measured costs; w: the weights (default the version's); K: a scale per
        (coin-day, strategy), default 1. A change of scale on a held position is a trade of |change| x the
        previous-close position, charged at the measured cost."""
        import backtest as bt
        w = pd.Series(self.weights if w is None else w).reindex(self.R.columns).fillna(0.0)
        K = self.ones() if K is None else K
        have = self.R.notna()
        m = self.m[:, None]
        Rw = self.R.fillna(0.0) * K * w * m
        Te = (self.T * K * w).where(have, 0.0) * m
        extra = ((K - self.prev_scale(K)).abs() * self.P.abs() * w).where(have, 0.0) * m
        Aw = (self.P * K * w).where(have, 0.0) * m
        keep = (have & (w > 0)).any(axis=1)
        gross = (Rw + Te * self.engine[:, None]).sum(axis=1)
        turn = (Te + extra).sum(axis=1)
        alloc = Aw.sum(axis=1)
        u, ratio = bt.units(alloc, self.money, self.unit)
        held = alloc.abs() > 1e-12
        notional = (alloc.abs() * self.money)[held].groupby(self.coin[held.to_numpy()]).median()
        size = {c: bt.order_size(notional.get(c, 0)) for c in set(self.coin)}
        meas = np.array([self.venue[c]["fee"] + 0.5 * self.venue[c]["spread"] + self.venue[c][f"slip{size[c]}"] for c in self.coin])
        net = gross * ratio - turn * ratio.abs() * meas
        return net[keep].groupby(level="day").mean()

    def common_records(self, w=None, K=None, start=None):
        """What the sizing measures (`sizing.md`, as the file's sizing_source): the books' returns R and positions P
        on the common records' coins (from `start` when given), scaled by K, and the weights w of the books held
        (weight above 0). Returns (R, P, w), one column a book held."""
        import coins as coin_rules
        common = [c + "USD" for c in coin_rules.common_record_coins()]
        on = self.R.index.get_level_values("coin").isin(common)
        if start is not None:
            on &= self.R.index.get_level_values("day") >= start
        K = self.ones() if K is None else K
        R, P = (self.R * K)[on], (self.P * K)[on]
        ww = pd.Series(self.weights if w is None else w).reindex(R.columns).fillna(0.0)
        cols = R.columns[ww > 0]
        return R[cols], P[cols], ww[cols]

    def version_factors(self, w=None, K=None, start=None):
        """The sizing a version with these weights (and scales K) would get (`sizing.md`: measured again when the
        weights change): `sizing.factors` on the common records' coins, as the file's sizing_source; its coin factors,
        correlation factor and worst fall at the factors (added 2026-12-10 for the judge's frame, `change.md`)."""
        import sizing as sz
        return sz.factors(*self.common_records(w, K, start), [c + "USD" for c in self.coins])

    def factors_fall(self, w=None, K=None, start=None):
        """The worst fall at the factors as the file's sizing_source measured it (common records' coins), with the
        records' returns and positions scaled by K: `version_factors`'s (one measure, since 2026-12-11)."""
        return self.version_factors(w, K, start)["worst_fall_at_the_factors"]

    def at_factors(self, coin_factors, correlation_factor):
        """A copy of the book sized at other coin factors and another correlation factor (added 2026-12-10 for the
        replay of the sizing, `common/replay.md`; the other methods are unchanged): every row's multiplier is the
        file's size x the given coin factor x the given correlation factor, and its `factors_fall` is the worst fall
        at those factors, measured by `sizing.fall_at_factors` (the function `sizing.factors` measures it with, since
        2026-12-11: the common records' coins, the books' weighted return summed per coin-day, x the coin factor,
        averaged over the coins day by day, x the correlation factor), on the days from `start` when given (the
        factors kept: `factors_fall` with a start measures them again on those days, the copy does not; the judge
        shows that fall only). `coin_factors`: {coin with or without "USD": factor}, every coin of the book. At the
        file's own factors the copy gives the book's measures (`test_sizing.py`)."""
        import copy
        import sizing as sz
        cf = {(c[:-3] if c.endswith("USD") else c): float(v) for c, v in coin_factors.items()}
        new = copy.copy(self)
        new.m = np.array([self.file["size"] * cf[c] * correlation_factor for c in self.coin])

        def factors_fall(w=None, K=None, start=None):
            R, _, ww = self.common_records(w, K, start)
            fall = sz.fall_at_factors(R, ww, {c + "USD": f for c, f in cf.items()}, correlation_factor,
                                      [c + "USD" for c in self.coins])
            return round(fall, 4)

        new.factors_fall = factors_fall
        return new


def measures(day):
    """Yearly return (chained), worst fall, Calmar, Sharpe (sqrt 365) of a daily return series."""
    eq = (1 + day).cumprod()
    yearly = float(eq.iloc[-1] ** (365 / len(day)) - 1)
    wf = float((1 - eq / eq.cummax()).max())
    sharpe = float(day.mean() / day.std() * math.sqrt(365))
    return {"yearly": round(yearly, 4), "worst_fall": round(wf, 4), "calmar": round(yearly / wf, 3), "sharpe": round(sharpe, 3)}


def falls(day, n=5):
    """The n deepest separate falls: peak day, trough day, recovery day (or None), depth."""
    eq = (1 + day).cumprod()
    dd = 1 - eq / eq.cummax()
    out, start = [], None
    for t, v in dd.items():
        if v > 0 and start is None:
            start = t
        if v == 0 and start is not None:
            seg = dd[start:t]
            out.append((start, seg.idxmax(), t, float(seg.max())))
            start = None
    if start is not None:
        seg = dd[start:]
        out.append((start, seg.idxmax(), None, float(seg.max())))
    out.sort(key=lambda x: -x[3])
    return [{"peak": str((pd.Timestamp(s) - pd.Timedelta(days=1)).date()), "trough": str(tr.date()),
             "recovered": None if r is None else str(r.date()), "depth": round(d, 4)} for s, tr, r, d in out[:n]]


def depth_in(day, start, end):
    """The deepest fall of a series inside (start, end]."""
    seg = day[(day.index > pd.Timestamp(start)) & ((day.index <= pd.Timestamp(end)) if end else True)]
    eq = (1 + seg).cumprod()
    return round(float((1 - eq / np.maximum(eq.cummax(), 1.0)).max()), 4)


def closes(coins):
    """The coins' daily closes on calendar days (a missing close stays missing); coins without "USD"."""
    out = {}
    for c in coins:
        d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"])
        d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        out[c] = d.drop_duplicates("day").set_index("day").close.sort_index()
    return pd.DataFrame(out).asfreq("D")
