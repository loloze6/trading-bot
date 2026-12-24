"""Dig 2, nineteenth look.   VENV_PYTHON calm/bounce2.py entry|sees   -> calm/tables/bounce_entry.csv, bounce_reads.csv
Written after bounce.py's tables, before these. FAULT FOUND in bounce.py's `entry` lines: a day's vote was divided by the coins that hit in the WHOLE day, not known at the buy (a day that recovers has few, and its early buys weighed more): "inside the fall" 145 and 67 bps is flattered. Those two lines are withdrawn.
ENTRY, counted without it: HOUR = each hour one vote (coins that pass one usual day down for the first time since they were above it, at that hour); ACCOUNT = 1/25 of the account a coin each time, gain over money used. Bought an hour later, kept 24 h, against the midnight after and kept 24 h for the same coins; depths 1, 2, 3 usual days; before costs; by year; errors from weeks. 3 depths x 2 counts x 2 entries = 12 a period.
READS: on days that follow a fall in agitation (a tenth of the coins or more), what goes with how much the fall family holds, and with the average coin's next day: share of coins that fell; depth; last 7 and 30 days; where the day closed in its range (0 = its low); dollars traded over 30 days; bitcoin's day less the coins'; the day before's own way; weekday Friday or not. 9 things x 2 answers. What it holds by, and that says the next day in both periods at 2 errors = what it sees. The strategies were written knowing 2018-25."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import bounce as B, goon, hind as Hh
from bounce import PR, T, HERE, YS, ev, save
def entry():
    R = []
    for g in PR:
        H, ag, ok, D, m, us, fall, sh, nx = B.base(g); u = us.reindex(H.index.normalize()).set_axis(H.index); mv = (H / H.shift(24) - 1) / u; x = 1e4 * (H.shift(-25) / H.shift(-1) - 1); y = 1e4 * (H.shift(-24) / H - 1); nm = pd.Series(np.where(H.index.hour == 23, np.arange(len(H)), np.nan), H.index).bfill(); j = nm.fillna(len(H) - 1).astype(int).to_numpy() + 1; j = np.minimum(j, len(H) - 1); late = pd.DataFrame(y.to_numpy()[j], H.index, H.columns); a, b = D.index[0], D.index[-1]
        for d in (1, 2, 3):
            un = (mv < -d) & ag; hit = un & ~(mv.shift(1) < -d); hit = hit & (hit.astype(int).rolling(24, min_periods=1).sum() == 1); hit = hit[a:b]
            for lab, z in (("an hour after the crossing", x), ("at the midnight after", late)):
                v = z.reindex(hit.index).where(hit); h = ev(v.mean(axis=1)); s, c = v.sum(axis=1), v.notna().sum(axis=1); q = Hh.ratio(s, c, s.index.to_period("W")); R.append({"years": g, "fall, usual days": d, "bought": lab, "buys": int(c.sum()), "hours": h[2], "each hour one vote": h[0], "account": f"{q[0]:.0f} ({q[0] / q[1]:+.1f})", **{str(t): round(float(s.loc[str(t)].sum() / max(1, c.loc[str(t)].sum()))) for t in (range(2019, 2022) if g == "2018-21" else YS)}})
    save(R, "bounce_entry")
def sees():
    X = pd.concat([pd.read_csv(HERE.parent / f"bot_by_strategy_{f}.csv.gz", parse_dates=["day"]) for f in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); fam = pd.read_csv(T / "hind_strategies.csv", index_col=0).family; X = X[(X.bar == "1d") & X.strategy.map(fam).fillna("").str.startswith("bounce")]; E = X.groupby("day").held.sum() / n; R = []
    for g in PR:
        H, ag, ok, D, m, us, fall, sh, nx = B.base(g); V = goon.prices(g)[1]; a = m.mean(axis=1); l = np.log1p(a).cumsum(); hd = H.index.normalize() + pd.Timedelta("1D"); hi, lo = H.groupby(hd).max(), H.groupby(hd).min(); pl = ((D - lo) / (hi - lo)).reindex(D.index).mean(axis=1); vd = V.groupby(hd).sum(min_count=20); vd = (vd / vd.rolling(30, min_periods=20).mean()).reindex(D.index).mean(axis=1); on = sh >= .1; nxt = nx(1).mean(axis=1); e = E.reindex(D.index).fillna(0)
        K = {"share of coins that fell": sh, "depth, usual days": (-m / us).where(fall).mean(axis=1), "last 7 days": l - l.shift(7), "last 30 days": l - l.shift(30), "where the day closed in its range": pl, "dollars traded": vd, "bitcoin's day less the coins'": m["BTC"] - a, "the day before's way": a.shift(1), "Friday bought (Saturday's day... no: the day that follows is Friday)": pd.Series((D.index.dayofweek == 4) * 1., D.index), "WHAT IT HOLDS itself": e}
        for k, s in K.items():
            r = {"years": g, "known at midnight": k[:34]}
            for lab, t in (("goes with what it holds", e), ("goes with the next day", nxt)): z = pd.concat([s, t], axis=1)[on].dropna(); q = (z.rank(pct=True) - .5) * 12 ** .5; u, er = Hh.ratio(q.iloc[:, 0] * q.iloc[:, 1], pd.Series(1., q.index), q.index.to_period("W")); r[lab] = f"{u:+.2f} ({u / er:+.1f})"; r["days"] = len(z)
            z = pd.concat([s, nxt], axis=1)[on].dropna(); r |= {str(y): round(float(z[z.index.year == y].rank().corr().iloc[0, 1]), 2) for y in (range(2019, 2022) if g == "2018-21" else YS)}; R.append(r)
    save(R, "bounce_reads")
if __name__ == "__main__": pd.set_option("display.width", 250); globals()[sys.argv[1]]()
