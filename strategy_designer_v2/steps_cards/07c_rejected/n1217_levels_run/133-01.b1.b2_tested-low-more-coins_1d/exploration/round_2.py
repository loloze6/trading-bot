import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo = b["low"].values.astype(float); c = b["close"].values.astype(float); n = len(b)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            piv = np.zeros(n, bool)
            for i in range(2, n - 2):
                if lo[i] < lo[i-1] and lo[i] < lo[i-2] and lo[i] < lo[i+1] and lo[i] < lo[i+2]:
                    piv[i] = True
            pidx = np.where(piv)[0]
            fc = b["forecast"].values.astype(float)
            for t in range(n):
                ps = pidx[(pidx + 2 <= t) & (pidx >= t - 90)]
                L = lo[ps]
                near = int(((L <= c[t]) & (L >= c[t]*0.98)).sum()) if len(L) else 0
                nearany = int((np.abs(L/c[t]-1) <= 0.02).sum()) if len(L) else 0
                crossed = int(((L > c[t]) & (L <= c[t-1])).sum()) if (len(L) and t > 0) else 0
                # times the crossed levels had been touched before (lows within 2% of the crossed level)
                if crossed:
                    lv = L[(L > c[t]) & (L <= c[t-1])].max()
                    prior_t = int((np.abs(L/lv-1) <= 0.02).sum())
                else:
                    prior_t = 0
                fall5 = t >= 5 and c[t] < c[t-5]
                rec = dict(coin=coin, w=int(w[1:]), t=t, day=day[t], near=near, nearany=nearany, crossed=crossed,
                           prior_t=prior_t, fall5=fall5, trend=b["regime_trend"].iloc[t],
                           agit=b["regime_agitation"].iloc[t], fc=fc[t], strat=(fc[t] < 0))
                for h in [3, 5, 10]:
                    rec[f"r{h}"] = c[t+h]/c[t]-1 if t + h < n else np.nan
                    rec[f"g{h}"] = (t % h == 0)
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in [3, 5, 10]:
        dr = df.loc[df[f"g{h}"], f"r{h}"].groupby(df["coin"]).mean()
        df[f"u{h}"] = df[f"r{h}"] - df["coin"].map(dr)

    def summ(sub, h):
        s = sub[sub[f"g{h}"]].dropna(subset=[f"u{h}"])
        if len(s) < 5: return pd.Series(dict(n=len(s)))
        m = s[f"u{h}"].mean()
        dd = (s[f"u{h}"] - m).groupby(s["day"]).sum(); G = len(dd)
        se = np.sqrt((dd**2).sum() * G/(G-1)) / len(s)
        return pd.Series(dict(n=len(s), days=G, mean_u=m, t=m/se, mean_r=s[f"r{h}"].mean()))

    out = {}
    F = df[(df.trend == "falling") & df.fall5]
    res = []
    for k, sub in [("near0", F[F.near == 0]), ("near1", F[F.near == 1]), ("near2+", F[F.near >= 2]),
                   ("near1+", F[F.near >= 1]), ("any1+", F[F.nearany >= 1]), ("any2+", F[F.nearany >= 2]),
                   ("strat_short", df[(df.trend == "falling") & df.strat])]:
        for h in [3, 5, 10]:
            r = summ(sub, h); r["grp"] = k; r["h"] = h; res.append(r)
    out["falling_fall5 groups (long-side u)"] = pd.DataFrame(res).set_index(["grp", "h"]).round(4)
    # stability of near1+ falling, h5, by window halves and agitation, by coin
    s = F[F.near >= 1]
    res = []
    for k, sub in [("w1-9", s[s.w <= 9]), ("w10-14", s[(s.w >= 10) & (s.w <= 14)]), ("w15-18", s[s.w >= 15]),
                   ("calm", s[s.agit == "calm"]), ("agitated", s[s.agit == "agitated"]),
                   ("unknown_ag", s[s.agit == "unknown"])]:
        r = summ(sub, 5); r["grp"] = k; res.append(r)
    for coin in s.coin.unique():
        r = summ(s[s.coin == coin], 5); r["grp"] = coin; res.append(r)
    out["falling near1+ h5 split"] = pd.DataFrame(res).set_index("grp").round(4)
    # strategy short cases by near count
    S = df[(df.trend == "falling") & df.strat]
    res = []
    for k in [0, 1, 2]:
        sub = S[S.near.clip(upper=2) == k]
        r = summ(sub, 5); r["near"] = k; res.append(r)
    out["strategy shorts by my near count h5"] = pd.DataFrame(res).set_index("near").round(4)
    # breaks in falling by prior touches of the crossed level
    B = df[(df.trend == "falling") & (df.crossed >= 1)]
    res = []
    for k in [1, 2, 3]:
        sub = B[B.prior_t.clip(upper=3) == k]
        for h in [3, 5, 10]:
            r = summ(sub, h); r["prior"] = k; r["h"] = h; res.append(r)
    out["falling breaks by prior touches"] = pd.DataFrame(res).set_index(["prior", "h"]).round(4)
    # graded: correlation near count vs u5 in falling fall5, grid
    g = F[F.g5].dropna(subset=["u5"])
    out["falling fall5 spearman near vs u5"] = pd.Series(dict(n=len(g),
        rho=__import__("scipy").stats.spearmanr(g.near, g.u5)[0]))
    return out
