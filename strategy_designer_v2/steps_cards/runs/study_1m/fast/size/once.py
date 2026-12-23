"""FALLS IN AGITATION with a QUANTITY bought once (the study session's warning: a position kept at constant size buys all the way down in a fall, for free, which flatters a rule that buys falls).
  VENV_PYTHON once.py      -> once.json, falls_once_top25_daily.csv
Written before its result; no new variant: the same rule, counted as an account would live it. Each 4-hour piece buys a fixed number of coins at the bar's close and sells that number 24 hours later; every coin bought or sold pays 9.5 bps, the orders of
one moment on one coin netted; the usual funding (0.0237 % a day). One bar late: everything 4 hours later. On the 25 (Kraken, Binance) and on the 25 most traded at the time (a coin that leaves the list is held to the end of its piece).
The figure WITH a fixed quantity replaces the other everywhere from now on, whatever it says. The candidate stands (rule 17) if Sharpe on the list is still at least 0.5 and it earns one bar late.
Expected: lower, by 0.1 to 0.4 of Sharpe. Beside it the bot, computed here (fast.py's own line is lost in a comment today)."""
import json, sys
import numpy as np, pandas as pd
import minutes, fast, candles, falls, top25
from attack import t_
from breaks import HERE
def units(x_pieces, C4, late=0, cost=fast.COST):
    """x_pieces: size bought at each bar's close (share of the coin's part, already divided by the 6 pieces) -> gain, costs, funding by bar"""
    P = C4.ffill(); q = (x_pieces / P).where(C4.notna(), 0).fillna(0)
    if late: q = (x_pieces.shift(late) / P).where(C4.notna(), 0).fillna(0)
    U = q.rolling(6, min_periods=1).sum(); g = U.shift(1).fillna(0) * P.diff().fillna(0); c = U.diff().fillna(U).abs() * P * cost; f = U.shift(1).fillna(0) * P.shift(1).fillna(0) * .000237 / 6; return g.fillna(0), c.fillna(0), f.fillna(0)
def pieces(C, M=None):
    from breaks import limits
    a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); q = a.rolling(24, min_periods=20).mean() / u; m = ((C / C.shift(24) - 1) / (u * 24 ** .5)).clip(-1, 1); x = (-m).clip(lower=0).where(q.gt(limits(q if M is None else q.where(M), .8), axis=0), 0).fillna(0); k = C.ffill().notna() if M is None else M
    if M is not None: x = x.where(M, 0)
    at = lambda z: z[z.index.hour % 4 == 3].pipe(lambda y: y.set_axis(y.index - pd.Timedelta("3h"))); return at(x) / 6, at(k)
def beside(d):
    bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; z = pd.concat({"bot": bot, "x": d}, axis=1).dropna(); v = z.rolling(90, min_periods=60).std(); v["x"] = np.maximum(v.x, z.x.expanding(60).std()); u = (z / v.shift(1).replace(0, np.nan)).dropna(); return {"correlation 1, 7, 30 days": [round(z.resample(f"{k}D").sum().corr().iloc[0, 1], 2) for k in (1, 7, 30)], "bot, then with a quarter of the risk": [fast.sh(u.bot), fast.sh(.75 * u.bot + .25 * u.x)]}
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parent / "scales")); import at_the_time as L
    px = L.merged("1h"); M = L.members(px, "1h"); R = {}
    for n, (C, m, a) in {"25, Kraken": (fast.panel("1h")["close"], None, "2016"), "25, Binance": (candles.panel("1h")["close"], None, "2018"), "25 most traded at the time": (px["close"], M, L.A)}.items():
        x, k = pieces(C, m); C4 = C.resample("4h").last(); k = k.reindex(C4.index).fillna(False).astype(bool); N = k.sum(axis=1).replace(0, np.nan)
        def day(late=0, cost=fast.COST): g, c, f = units(x.reindex(C4.index).fillna(0), C4, late, cost); return (g - c - f).sum(axis=1).div(N).fillna(0).resample("D").sum()[a:]
        d = day(); on = d.ne(0).idxmax() if n != "25 most traded at the time" else d.index[0]; d = d[on:]; e = (1 + d).cumprod(); g, c, f = units(x.reindex(C4.index).fillna(0), C4); R[n] = o = {"sharpe": fast.sh(d), "t": t_(d), "one bar late": fast.sh(day(1)[on:]), "double cost": fast.sh(day(0, 2 * fast.COST)[on:]), "20 bps a side": fast.sh(day(0, 2e-3)[on:]), "bps a dollar": round(1e4 * float(g[a:].sum().sum() / (c[a:].sum().sum() / fast.COST)), 1), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "a day %": round(100 * d.mean(), 4), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1), "without the 10, 20 best days, t": [t_(d.sort_values()[:-10]), t_(d.sort_values()[:-20])], **beside(d)}
        print(n, json.dumps(o, default=float), flush=True)
        if m is not None: d.rename("falls_once_top25").to_csv(HERE / "falls_once_top25_daily.csv", float_format="%.6g")
    (HERE / "once.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
