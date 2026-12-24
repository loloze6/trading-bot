"""The figures of a set of positions on a set of hourly prices, at several costs and one hour late, by fast.run (the same as fast.judge's, shorter).  figures(pos, close) -> dict
filled(k): prices one could have had on Binance: the average price of minute k after each hour's close (fetch_minutes.py), stamped as that hour's close: a position decided at the close is
bought and sold there. first_trade(px): on Kraken SPOT, the first trade AFTER the signal (the next hour's open); NOT for Kraken Futures' trade candles, whose open is the close before: first_trade.py; an hour without a trade has no price, the position waits.
Why this can't leak: a fill is after the close at which the position was decided; to 2021-12-31."""
import pandas as pd
import signals as S, fast
def figures(pos, close, costs=(9.5, 15, 20)):
    px = close if isinstance(close, dict) else fast.panel_from(close, "1h"); out = {}
    for late in (0, 1):
        h, r, g, c, f, t, n = fast.run(pos, px, late, 1.0); D = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); on = h.abs().sum(axis=1).resample("D").sum() > 0; a, b = (D(g) - D(f))[on.idxmax():], D(c)[on.idxmax():]
        for k in costs: d = a - b * k * 1e-4; out[f"{k} bps" + (", late" if late else "")] = fast.sh(d); (out.update({"t": round(float(d.mean() / d.std() * len(d) ** .5), 2), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "bps a dollar traded": round(1e4 * float(D(g).sum() / D(c).sum()), 1), "dollars traded a day, of the account": round(float(b.mean()), 2)}) if k == 9.5 and not late else None)
    return out
def filled(k, C):
    m = pd.read_pickle(S.CACHE / "minutes.pkl")[k]; m = m.set_axis(m.index - pd.Timedelta("1h")).reindex(index=C.index, columns=C.columns); return m.where(C.notna())
def first_trade(px, C=None): o = px["open"].shift(-1); return o.where(px["close"].ffill().notna())
