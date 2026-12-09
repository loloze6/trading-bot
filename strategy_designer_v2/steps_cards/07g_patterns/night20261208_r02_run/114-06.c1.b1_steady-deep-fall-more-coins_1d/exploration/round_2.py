import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    recs = {7: [], 14: []}
    for coin, wins in data["bars"].items():
        fr = {7: [], 14: []}
        tmp = {7: [], 14: []}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            r28 = c / c.shift(28) - 1
            neg = r1.clip(upper=0).abs(); pos = r1.clip(lower=0)
            def sb(x):
                s = x.rolling(28).sum()
                top = x.rolling(28).apply(lambda a: np.sort(a)[-3:].sum(), raw=True)
                return 1 - top / s
            ls = sb(neg); gs = sb(pos)
            vol = r1.rolling(28).std()
            r1z = r1 / vol.shift(1)
            wn = int(w[1:])
            for h in (7, 14):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                g = pd.DataFrame({"coin": coin, "half": "w1-9" if wn <= 9 else "w10-18",
                                  "day": b["timestamp"].iloc[idx].astype(str).str[:10].values,
                                  "r1": r1.iloc[idx].values, "r1z": r1z.iloc[idx].values, "r28": r28.iloc[idx].values,
                                  "ls": ls.iloc[idx].values, "gs": gs.iloc[idx].values,
                                  "fwd": fwd.iloc[idx].values,
                                  "tr": b["regime_trend"].iloc[idx].values, "ag": b["regime_agitation"].iloc[idx].values})
                tmp[h].append(g); fr[h].append(fwd.iloc[idx])
        for h in (7, 14):
            drift = pd.concat(fr[h]).mean()
            for g in tmp[h]:
                g["ex"] = g["fwd"] - drift
                recs[h].append(g)
    def summ(df):
        d = df.dropna(subset=["ex"])
        if len(d) < 5:
            return pd.Series({"n": len(d), "days": 0, "mean": np.nan, "t": np.nan})
        m = d["ex"].mean()
        s = (d["ex"] - m).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(d)
        return pd.Series({"n": len(d), "days": d["day"].nunique(), "mean": m, "t": m / se})
    for h in (7, 14):
        G = pd.concat(recs[h]).dropna(subset=["ex", "r28", "r1z"])
        G["reg"] = G["tr"].astype(str) + " " + G["ag"].astype(str)
        G["zq"] = pd.qcut(G["r1z"], 5, labels=False)
        out[f"h{h} by 1d z-move quintile"] = G.groupby("zq").apply(summ)
        if h == 7:
            out["h7 1d z quintile x half"] = G.groupby(["half", "zq"]).apply(summ)
            out["h7 1d z quintile x agitation"] = G.groupby(["ag", "zq"]).apply(summ)
            out["h7 1d z quintile x trend"] = G.groupby(["tr", "zq"]).apply(summ)
            # coin consistency: top quintile minus rest sign per coin
            cc = G.groupby("coin").apply(lambda d: d.loc[d.zq == 4, "ex"].mean() - d.loc[d.zq < 4, "ex"].mean())
            out["h7 top z quintile minus rest, per coin"] = cc
        G["dir"] = np.where(G["r28"] < 0, "fall", "rise")
        G["sm"] = np.where(G["dir"] == "fall", G["ls"], G["gs"])
        G["smq"] = G.groupby("dir")["sm"].transform(lambda s: pd.qcut(s, 3, labels=["jumpy", "mid", "smooth"]))
        out[f"h{h} dir x smooth"] = G.groupby(["dir", "smq"]).apply(summ)
        if h == 14:
            out["h14 regime x dir"] = G.groupby(["reg", "dir"]).apply(summ)
            fc = G[G["reg"] == "falling calm"]
            out["h14 falling calm: fall smoothness tercile"] = fc[fc.dir == "fall"].groupby("smq").apply(summ)
            ca = G[G["reg"] == "choppy agitated"]
            ca = ca.assign(rq=pd.qcut(ca["r28"], 3, labels=["down", "mid", "up"]))
            out["h14 choppy agitated by 28d tercile"] = ca.groupby("rq").apply(summ)
            ra = G[G["reg"] == "rising agitated"]
            ra = ra.assign(rq=pd.qcut(ra["r28"], 3, labels=["down", "mid", "up"]))
            out["h14 rising agitated by 28d tercile"] = ra.groupby("rq").apply(summ)
    return out
