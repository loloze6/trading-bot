"""Size, sixth question: in agitation a day's move comes back (sign2.py). WHOSE move: the whole market's, or the coin's own beside the others?
  VENV_PYTHON parts.py      -> parts.json, daily series parts_daily.csv
RULES AND BAR, written and committed before any result (the time is the commit's). Known when written: betting against the last 24 hours' move in agitation, held 24 hours: Sharpe 0.90 (Kraken, 25), 1.21 (Binance, 25), 1.81 (124 others); buying
after falls gives most of it. If the coin's own part carries it, it can be hedged (as much sold as bought) and gets steadier; if the market's part does, it is a few large bets on falls, and stays so.
- Always: 4-hour bars, move of 24 hours in usual moves cut at 1, agitation = the highest fifth of the coin's own swing ratio, held 24 hours, costs and funding of fast.py. M = the average of the moves over the coins of the list.
- market: every coin of the list bet against M, when the average coin's ratio is in the highest fifth of ITS OWN year before.
- own: each agitated coin bet against (its move - M).            own, hedged: the same, less the average position over the list (as much bought as sold).
- falls: each agitated coin that fell is bought, nothing sold.   wide: `agitated against` unchanged on one list, our 25 and the 40 others most traded that quarter.
- 5 variants, 106 in all: **bar t at least 3.6** on the 25 coins on Kraken from 2016 (`wide`: Binance from 2018, its only place), sharpe above 0 in 3 of 4 years 2018 to 2021, earning one bar late. Shown on Binance's 25, the 124 others and the wide list as well.
- Expected: the market's part earns most (coins fall together); own hedged a Sharpe of 0.5 to 1 before costs. If own hedged earns over 1 after costs in all places, the next step is there.
Why this can't leak: averages over the coins of the same closed bar; the rest as in sign2.py."""
import json
import numpy as np, pandas as pd
import minutes, fast, candles, sign2
from attack import book, t_
from breaks import limits, HERE
def parts(H, ok, ref):
    """hourly closes, coins in the list hour by hour -> sizes at the end of each 4-hour bar"""
    q, u = sign2.ratio(H); m = ((H / H.shift(24) - 1) / (u * 24 ** .5)).clip(-1, 1).where(ok); hi = limits(ref, .8).reindex(q.index); agi = q.gt(hi, axis=0) & ok & m.notna(); M = m.mean(axis=1); Q = q.where(ok).mean(axis=1).to_frame("m"); s = Q.m.copy() * np.nan
    for p in Q.index.to_period("M").unique():
        z = Q.m[p.start_time - pd.Timedelta("365D"):p.start_time - pd.Timedelta("1h")].dropna(); i = Q.index.to_period("M") == p; s[i] = z.quantile(.8) if len(z) > 2000 else np.nan
    own = -(m.sub(M, axis=0)).where(agi, 0); X = {"agitated against (known)": -m.where(agi, 0), "market": m.notna().mul(-M * (Q.m > s), axis=0) * 1., "own": own, "own, hedged": own.sub(own.sum(axis=1) / m.notna().sum(axis=1).replace(0, np.nan), axis=0).where(m.notna(), 0), "falls": (-m.where(agi, 0)).clip(lower=0)}
    out = {}
    for k, x in X.items(): x = x.fillna(0); x = x[x.index.hour % 4 == 3]; x.index = x.index - pd.Timedelta("3h"); out[k] = x.rolling(6, min_periods=1).mean()
    return out
if __name__ == "__main__":
    K, B = fast.panel("1h")["close"], candles.panel("1h")["close"]; O, ok = sign2.others(); O, ok = O["2017-08":], ok["2017-08":]; rb = sign2.ratio(B)[0]; I = B.index.union(O.index); W = pd.concat([B.reindex(I), O.reindex(I)], axis=1); wk = pd.concat([B.reindex(I).notna(), ok.reindex(I).fillna(False).astype(bool)], axis=1)
    P = {"25, Kraken": (K, K.notna(), sign2.ratio(K)[0], "2016"), "25, Binance": (B, B.notna(), rb, "2018"), "124 others": (O, ok, rb, "2018"), "wide": (W, wk, rb, "2018")}; R, D = {}, {}
    print("place | variant | bps a dollar | sharpe before costs, after, t | one bar late | double cost | years | worst fall %, best 10 days % of total | with the bot"); bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]
    for pl, (H, k, ref, a) in P.items():
        C4 = H.resample("4h").last()[a:]; k4 = k[k.index.hour % 4 == 0].reindex(C4.index).fillna(False).astype(bool)
        for v, x in parts(H, k, ref).items():
            x = x.reindex(C4.index).fillna(0); g, c, f, h = book(x, C4, k4); day = lambda z: z.sum(axis=1).resample("D").sum(); d = day(g - c - f); g1, c1, f1, _ = book(x, C4, k4, late=1); e = (1 + d).cumprod(); s = d.sort_values(ascending=False); y = pd.concat([d, bot], axis=1).dropna().resample("7D").sum()
            R[f"{pl}: {v}"] = o = {"bps a dollar": round(1e4 * g.sum().sum() / h.diff().abs().sum().sum(), 1), "sharpe before costs": fast.sh(day(g)), "sharpe": fast.sh(d), "t": t_(d), "one bar late": fast.sh(day(g1 - c1 - f1)), "double cost": fast.sh(day(g - 2 * c - f)), "years": {int(i): fast.sh(z) for i, z in d.groupby(d.index.year)}, "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1), "best 10 days": round(float(s[:10].sum() / d.sum()), 2), "bot": round(float(y.corr().iloc[0, 1]), 2)}
            D[f"{pl}: {v}"] = d; print(pl, "|", v, "|", o["bps a dollar"], "|", o["sharpe before costs"], o["sharpe"], o["t"], "|", o["one bar late"], "|", o["double cost"], "|", *o["years"].values(), "|", o["worst fall %"], o["best 10 days"], "|", o["bot"], flush=True)
    (HERE / "parts.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); pd.DataFrame(D).to_csv(HERE / "parts_daily.csv", float_format="%.5g")
