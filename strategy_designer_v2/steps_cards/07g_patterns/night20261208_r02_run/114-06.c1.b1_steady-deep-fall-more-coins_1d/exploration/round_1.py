import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 28
    rows = []
    drows = []
    for coin, wins in data["bars"].items():
        # coin normal drift
        grid_all = []
        per = {}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            r28 = c / c.shift(H) - 1
            neg = r1.clip(upper=0).abs(); pos = r1.clip(lower=0)
            def share_beyond(x):
                s = x.rolling(H).sum()
                top = x.rolling(H).apply(lambda a: np.sort(a)[-3:].sum(), raw=True)
                return 1 - top / s
            ls = share_beyond(neg); gs = share_beyond(pos)
            vol = r1.rolling(28).std()
            fwd = c.shift(-H) / c - 1
            fwd7 = c.shift(-7) / c - 1
            idx = np.arange(0, len(b), H)
            g = pd.DataFrame({"coin": coin, "w": w, "day": b["timestamp"].iloc[idx].astype(str).str[:10].values,
                              "r28": r28.iloc[idx].values, "ls": ls.iloc[idx].values, "gs": gs.iloc[idx].values,
                              "fwd": fwd.iloc[idx].values, "fc": b["forecast"].iloc[idx].values,
                              "tr": b["regime_trend"].iloc[idx].values, "ag": b["regime_agitation"].iloc[idx].values,
                              "vol": vol.iloc[idx].values})
            per[w] = g
            grid_all.append(fwd.iloc[idx])
            # 7d grid for short-horizon checks
            idx7 = np.arange(0, len(b), 7)
            d = pd.DataFrame({"coin": coin, "r1": r1.iloc[idx7].values, "r28": r28.iloc[idx7].values,
                              "ls": ls.iloc[idx7].values, "gs": gs.iloc[idx7].values,
                              "fwd7": fwd7.iloc[idx7].values, "wd": pd.to_datetime(b["timestamp"].iloc[idx7]).dt.weekday.values,
                              "tr": b["regime_trend"].iloc[idx7].values, "ag": b["regime_agitation"].iloc[idx7].values})
            drows.append(d)
        drift = pd.concat(grid_all).mean()
        for g in per.values():
            g["ex"] = g["fwd"] - drift
            rows.append(g)
    G = pd.concat(rows).dropna(subset=["fwd", "r28"])
    D = pd.concat(drows).dropna(subset=["fwd7", "r28"])
    def summ(df, col="ex"):
        x = df[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    G["dir"] = np.where(G["r28"] < 0, "fall", "rise")
    G["sm"] = np.where(G["dir"] == "fall", G["ls"], G["gs"])
    G["smq"] = G.groupby("dir")["sm"].transform(lambda s: pd.qcut(s, 3, labels=["jumpy", "mid", "smooth"]))
    G["mq"] = G.groupby("dir")["r28"].transform(lambda s: pd.qcut(s.abs(), 3, labels=["small", "mid", "large"]))
    out["dir x smooth"] = G.groupby(["dir", "smq"]).apply(summ)
    out["dir x size"] = G.groupby(["dir", "mq"]).apply(summ)
    out["dir x size x smooth"] = G.groupby(["dir", "mq", "smq"]).apply(summ)
    G["reg"] = G["tr"].astype(str) + " " + G["ag"].astype(str)
    out["dir x regime"] = G.groupby(["reg", "dir"]).apply(summ)
    out["regime all"] = G.groupby("reg").apply(summ)
    G["vq"] = pd.qcut(G["vol"], 3, labels=["lowvol", "midvol", "highvol"])
    out["dir x vol"] = G.groupby(["dir", "vq"]).apply(summ)
    # 7d: after big daily moves
    D["r1q"] = pd.qcut(D["r1"], 5, labels=False)
    out["7d after 1d move quintile"] = D.groupby("r1q").apply(lambda d: summ(d, "fwd7"))
    D["r28q"] = pd.qcut(D["r28"], 5, labels=False)
    out["7d after 28d quintile"] = D.groupby("r28q").apply(lambda d: summ(d, "fwd7"))
    # book by regime
    bl = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            gain = b["postRebalance_current_allocation"] * (b["close"].shift(-1) / b["close"] - 1)
            bl.append(pd.DataFrame({"g": gain, "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                                    "pos": b["postRebalance_current_allocation"] != 0}))
    B = pd.concat(bl).dropna()
    out["book bar gain by regime (bps)"] = B.groupby("reg").apply(lambda d: pd.Series({"n": len(d), "pos_share": d["pos"].mean(), "mean_bps": d["g"].mean() * 1e4, "t": d["g"].mean() / (d["g"].std() / np.sqrt(len(d)))}))
    return out
