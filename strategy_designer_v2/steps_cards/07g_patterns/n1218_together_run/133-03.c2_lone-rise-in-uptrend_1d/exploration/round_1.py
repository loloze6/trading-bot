def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            r3 = c / c.shift(3) - 1
            o3 = O / O.shift(3) - 1
            n_ok = o3.notna().sum(axis=1)
            up = (o3 > 0).sum(axis=1)
            dn = (o3 < 0).sum(axis=1)
            share_up = np.where(n_ok > 0, up / n_ok.replace(0, np.nan), np.nan)
            mkt3 = o3.mean(axis=1)
            vol20 = c.pct_change().rolling(20).std()
            for h in (3, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "win": w, "h": h, "day": b["timestamp"].iloc[idx].astype(str).str[:10].values,
                    "r3": r3.iloc[idx].values, "share_up": np.asarray(share_up)[idx], "mkt3": mkt3.iloc[idx].values,
                    "z": (r3 / (vol20 * np.sqrt(3))).iloc[idx].values,
                    "fwd": fwd.iloc[idx].values, "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values,
                    "fc": b["forecast"].iloc[idx].values})
                rows.append(d)
    df = pd.concat(rows)
    df = df.dropna(subset=["fwd", "r3", "share_up"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["unus"] = df["fwd"] - df["drift"]
    df["dir"] = np.sign(df["r3"])
    # signed unusual move in the direction of own move
    df["s_unus"] = df["unus"] * df["dir"]
    df["breadth_side"] = np.where(df["dir"] > 0, df["share_up"], 1 - df["share_up"])  # share of others moving with coin
    df["bgrp"] = pd.cut(df["breadth_side"], [-0.01, 0.34, 0.66, 1.01], labels=["alone", "split", "broad"])
    df["big"] = df["z"].abs() > df["z"].abs().median()
    def tclus(g, col="s_unus"):
        s = g.groupby("day")[col].sum()
        D = len(s)
        if D < 3: return pd.Series({"n": len(g), "days": D, "mean": g[col].mean(), "t": np.nan})
        t = s.mean() / (s.std(ddof=1) / np.sqrt(D)) if s.std() > 0 else np.nan
        return pd.Series({"n": len(g), "days": D, "mean": g[col].mean(), "t": t})
    out = {}
    for h in (3, 10):
        g = df[df.h == h]
        out[f"h{h} dir x breadth (signed unusual, cont>0)"] = g.groupby(["dir", "bgrp"]).apply(tclus)
        out[f"h{h} big moves dir x breadth"] = g[g.big].groupby(["dir", "bgrp"]).apply(tclus)
        out[f"h{h} trend x breadth"] = g.groupby(["trend", "bgrp"]).apply(tclus)
        out[f"h{h} agit x breadth"] = g.groupby(["agit", "bgrp"]).apply(tclus)
        out[f"h{h} market 3d move tercile (raw unusual, long)"] = g.groupby(pd.qcut(g["mkt3"], 5)).apply(lambda x: tclus(x, "unus"))
    # book days by weekday & largest loss context
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin))
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["coin daily return by weekday"] = D.groupby("wd")["coin_return"].agg(["count", "mean", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    return out
