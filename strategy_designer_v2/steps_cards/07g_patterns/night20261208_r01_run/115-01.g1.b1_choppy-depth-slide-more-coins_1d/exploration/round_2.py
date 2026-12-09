import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            hi = c.rolling(30, min_periods=30).max()
            sd = r1.rolling(30, min_periods=20).std()
            depth = (c / hi - 1) / sd
            rawd = c / hi - 1
            fwd = c.shift(-H) / c - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            # realised book-like gain of position over next H bars (sum of bar gains)
            g1 = pos * (c.shift(-1) / c - 1)
            n = len(b)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                rows.append(dict(coin=coin, w=w, wi=int(w[1:]), trend=b["regime_trend"].iloc[i],
                                 agit=b["regime_agitation"].iloc[i], depth=depth.iloc[i], rawd=rawd.iloc[i],
                                 fwd=fwd.iloc[i], fc=float(b["forecast"].iloc[i]), pos=pos.iloc[i],
                                 bookg=g1.iloc[i:i + H].sum(),
                                 day=pd.Timestamp(b["timestamp"].iloc[i]).normalize()))
    g = pd.DataFrame(rows)
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
    out = {}
    ch = g[g.trend == "choppy"].dropna(subset=["depth", "ex"]).copy()

    def reg(df, x, y="ex"):
        d = df[[x, y, "day"]].dropna()
        if len(d) < 20: return pd.Series({"n": len(d), "slope": np.nan, "t": np.nan, "corr": np.nan})
        s = stats.linregress(d[x], d[y])
        return pd.Series({"n": len(d), "days": d["day"].nunique(), "slope": s.slope, "t": s.slope / s.stderr, "corr": s.rvalue})
    tab = {}
    for x in ["depth", "rawd", "fc"]:
        tab[("choppy all", x)] = reg(ch, x)
        tab[("choppy fc!=0", x)] = reg(ch[ch.fc != 0], x)
    out["choppy: ex on raw depth vs forecast"] = pd.DataFrame(tab).T
    out["corr depth vs forecast choppy"] = float(ch[["depth", "fc"]].corr().iloc[0, 1])

    # depth quintiles (pooled cut points across all regimes) for choppy, early vs late windows
    allq = g.dropna(subset=["depth"]).copy()
    edges = allq["depth"].quantile([0, .2, .4, .6, .8, 1]).values
    edges[0] -= 1e-9; edges[-1] += 1e-9
    allq["dq"] = pd.cut(allq["depth"], edges, labels=False)
    allq["half"] = np.where(allq["wi"] <= 13, "w1-13", "w14-18")
    c2 = allq[allq.trend == "choppy"]
    out["choppy depth q by half mean ex"] = c2.pivot_table(index="dq", columns="half", values="ex", aggfunc=["mean", "count"])
    out["choppy depth q: forecast and position mean"] = c2.groupby("dq")[["fc", "pos", "bookg", "ex", "fwd"]].mean()
    # t of deepest quintile ex, days clustered
    deep = c2[c2.dq == 0]
    dd = deep.groupby("day")["ex"].sum()
    out["choppy deepest q: mean ex, t by day, n days"] = pd.Series({"mean": deep["ex"].mean(), "t": dd.mean() / dd.std(ddof=1) * np.sqrt(len(dd)) * len(dd) / len(deep) / (len(dd)/len(deep)), "n": len(deep), "days": len(dd)})
    # rising agitated / rising all: same depth slope, by half
    r = allq[allq.trend == "rising"]
    out["rising depth q by half mean ex"] = r.pivot_table(index="dq", columns="half", values="ex", aggfunc=["mean", "count"])
    out["rising depth slope by agit (days)"] = pd.DataFrame({a: reg(df, "depth") for a, df in r.groupby("agit")}).T
    # all regimes except falling: depth slope by half
    nf = allq[allq.trend != "falling"]
    out["non-falling depth slope by half"] = pd.DataFrame({h: reg(df, "depth") for h, df in nf.groupby("half")}).T
    out["choppy depth slope by half"] = pd.DataFrame({h: reg(df, "depth") for h, df in c2.groupby("half")}).T
    return out
