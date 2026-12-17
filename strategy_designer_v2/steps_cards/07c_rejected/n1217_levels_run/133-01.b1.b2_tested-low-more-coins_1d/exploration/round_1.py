import numpy as np, pandas as pd

def explore(data):
    H = [1, 3, 5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo = b["low"].values.astype(float); hi = b["high"].values.astype(float)
            c = b["close"].values.astype(float); n = len(b)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            piv = np.zeros(n, bool)
            for i in range(2, n - 2):
                if lo[i] < lo[i-1] and lo[i] < lo[i-2] and lo[i] < lo[i+1] and lo[i] < lo[i+2]:
                    piv[i] = True
            pidx = np.where(piv)[0]
            for t in range(n):
                ps = pidx[(pidx + 2 <= t) & (pidx >= t - 90)]
                L = lo[ps]
                near = ((L <= c[t]) & (L >= c[t] * 0.98)).sum() if len(L) else 0
                crossed = ((L > c[t]) & (L <= c[t-1])).sum() if (len(L) and t > 0) else 0
                fall5 = t >= 5 and c[t] < c[t-5]
                rec = dict(coin=coin, w=w, t=t, day=day[t], near=near, crossed=crossed, fall5=fall5,
                           trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                           fc=b["forecast"].iloc[t])
                for h in H:
                    rec[f"r{h}"] = c[t+h]/c[t]-1 if t + h < n else np.nan
                    rec[f"g{h}"] = (t % h == 0)
                rows.append(rec)
    df = pd.DataFrame(rows)
    drift = {h: df.loc[df[f"g{h}"], f"r{h}"].groupby(df["coin"]).mean() for h in H}
    for h in H:
        df[f"u{h}"] = df[f"r{h}"] - df["coin"].map(drift[h])

    def summ(sub, h):
        s = sub[sub[f"g{h}"]].dropna(subset=[f"u{h}"])
        if len(s) < 5: return pd.Series(dict(n=len(s)))
        d = s.groupby("day")[f"u{h}"].sum(); G = len(d)
        m = s[f"u{h}"].mean()
        se = np.sqrt((d - d.mean()*0 - m * s.groupby("day").size()).pow(2).sum() * G/(G-1)) / len(s)
        return pd.Series(dict(n=len(s), days=G, mean_u=m, t=m/se if se > 0 else np.nan, mean_r=s[f"r{h}"].mean()))

    out = {}
    df["nearb"] = df["near"].clip(upper=4)
    df["crossb"] = df["crossed"].clip(upper=3)
    # retest situation (fall5) by count, horizon, falling vs all
    res = []
    for reg in ["falling", "rising", "choppy", "all"]:
        sub0 = df if reg == "all" else df[df.trend == reg]
        for k in range(5):
            sub = sub0[(sub0.nearb == k) & sub0.fall5]
            for h in [3, 5, 10, 20]:
                r = summ(sub, h); r["reg"] = reg; r["near"] = k; r["h"] = h; res.append(r)
    out["retest_by_count (u=long-side unusual)"] = pd.DataFrame(res).set_index(["reg", "near", "h"]).round(4).query("h in [5,20]")
    res = []
    for reg in ["falling", "rising", "choppy", "all"]:
        sub0 = df if reg == "all" else df[df.trend == reg]
        for k in range(4):
            sub = sub0[sub0.crossb == k]
            for h in [1, 5, 10, 20]:
                r = summ(sub, h); r["reg"] = reg; r["crossed"] = k; r["h"] = h; res.append(r)
    out["break_by_levels_crossed"] = pd.DataFrame(res).set_index(["reg", "crossed", "h"]).round(4).query("crossed>0 or reg=='all'")
    # falling retest near>=3 by agitation
    res = []
    for ag in ["calm", "agitated"]:
        sub = df[(df.trend == "falling") & (df.agit == ag) & (df.near >= 2) & df.fall5]
        for h in [5, 10, 20]:
            r = summ(sub, h); r["ag"] = ag; r["h"] = h; res.append(r)
    out["falling_near2plus_by_agit"] = pd.DataFrame(res).set_index(["ag", "h"]).round(4)
    return out
