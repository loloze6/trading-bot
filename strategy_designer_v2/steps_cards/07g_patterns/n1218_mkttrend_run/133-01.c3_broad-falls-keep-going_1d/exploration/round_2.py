def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def build(H, P):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float)
                oc = [k for k in b.columns if k.startswith("other_close_")]
                closes = pd.concat([c.rename("self")] + [b[k].astype(float) for k in oc], axis=1)
                d1 = closes.pct_change()
                up = (d1 > 0).sum(axis=1); dn = (d1 < 0).sum(axis=1); n = d1.notna().sum(axis=1)
                br1 = (up - dn) / n.replace(0, np.nan)
                rP = closes / closes.shift(P) - 1
                mvol = d1.iloc[:, 1:].mean(axis=1).rolling(60, min_periods=20).std()
                ovol = d1["self"].rolling(60, min_periods=20).std()
                df = pd.DataFrame({"coin": coin, "ts": b["timestamp"].astype(str),
                    "breadth": br1.rolling(P).mean(),
                    "mktz": rP.iloc[:, 1:].mean(axis=1) / (mvol * np.sqrt(P)),
                    "ownz": rP["self"] / (ovol * np.sqrt(P)),
                    "fwd": c.shift(-H) / c - 1,
                    "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                    "trend": b["regime_trend"].astype(str)})
                rows.append(df.iloc[::H])
        D = pd.concat(rows).dropna(subset=["fwd", "breadth", "mktz", "ownz"])
        D["unus"] = D["fwd"] - D["coin"].map(D.groupby("coin")["fwd"].mean())
        return D
    def stat(g, col="unus"):
        x = g[col]; s = x.groupby(g["ts"]).sum()
        if len(x) < 5: return pd.Series({"mean%": np.nan, "t": np.nan, "cases": len(x), "days": len(s)})
        return pd.Series({"mean%": 100 * x.mean(), "t": x.sum() / np.sqrt((s ** 2).sum()), "cases": len(x), "days": len(s)})
    def signed(D, key):
        g = D.copy(); g["v"] = g["unus"] * g[key]
        g["v"] = g["v"] / g[key].abs().mean()
        return stat(g, "v")
    res = {}
    for P in [3, 5, 10]:
        for H in [3, 5, 10]:
            D = build(H, P)
            res[f"P{P} H{H}"] = pd.concat({"breadth": signed(D, "breadth"), "mktz": signed(D, "mktz"),
                                           "ownz": signed(D, "ownz")}).unstack()[["mean%", "t"]].stack()
    out["graded sign-weighted unusual (breadth, market z, own z), P past days x H horizon"] = pd.DataFrame(res).T
    D = build(5, 3)
    out["P3H5 breadth-signed by regime"] = D.groupby("reg").apply(lambda g: signed(g, "breadth"))
    out["P3H5 ownz-signed by regime"] = D.groupby("reg").apply(lambda g: signed(g, "ownz"))
    D["half"] = np.where(D["ts"] < D["ts"].median(), "first half", "second half")
    out["P3H5 breadth-signed by half"] = D.groupby("half").apply(lambda g: signed(g, "breadth"))
    # own vs market: does own move continue when it opposes market?
    D["agree"] = np.where(np.sign(D["ownz"]) == np.sign(D["mktz"]), "own agrees market", "own opposes market")
    out["ownz-signed by agree"] = D.groupby("agree").apply(lambda g: signed(g, "ownz"))
    out["mktz-signed by agree"] = D.groupby("agree").apply(lambda g: signed(g, "mktz"))
    D["bq"] = pd.qcut(D["breadth"].rank(method="first"), 6, labels=False)
    out["rising agitated breadth sextiles"] = D[D["reg"] == "rising agitated"].groupby("bq").apply(stat)
    D10 = build(10, 10)
    D10["bq"] = pd.qcut(D10["breadth"].rank(method="first"), 5, labels=False)
    out["P10H10 breadth quintiles"] = D10.groupby("bq").apply(stat)
    return out
