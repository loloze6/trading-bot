def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    base = {}
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allret += list(c[idx + H] / c[idx] - 1)
        base[coin] = np.mean(allret)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            hh = h.rolling(30).max(); ll = l.rolling(30).min()
            f = pd.DataFrame({
                "rp30": (c - ll) / (hh - ll),
                "r20": c / c.shift(20) - 1,
                "r5": c / c.shift(5) - 1,
                "r1": c / c.shift(1) - 1,
                "cl": (c - l) / (h - l),
                "width": ((h - l) / c) / ((h - l) / c).rolling(30).mean(),
                "volr": v / v.rolling(20).mean(),
                "vol20": c.pct_change().rolling(20).std(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            f["fwd"] = c.shift(-H) / c - 1
            f["fwd2"] = c.shift(-2) / c - 1
            f["reg"] = b["regime_trend"] + " " + b["regime_agitation"]
            f["coin"] = coin; f["win"] = w
            f["pos"] = np.arange(len(b))
            f = f[(f["pos"] % H == 0) & f["fwd"].notna()]
            f["ex"] = f["fwd"] - base[coin]
            rows.append(f)
    d = pd.concat(rows)
    ca = d[d["reg"] == "choppy agitated"].copy()

    def tday(x):
        g = x.groupby("day")["dev"].sum()
        n = len(x); G = len(g)
        if G < 3: return np.nan
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / n
        return x["dev"].mean() / se

    def table(df, col, q=5):
        df = df.dropna(subset=[col]).copy()
        df["b"] = pd.qcut(df[col], q, labels=False, duplicates="drop")
        out = []
        for k, x in df.groupby("b"):
            x = x.copy(); x["dev"] = x["ex"]
            out.append({"bin": k, "lo": x[col].min(), "hi": x[col].max(), "n": len(x),
                        "days": x["day"].nunique(), "mean_ex%": 100 * x["ex"].mean(), "t": tday(x)})
        return pd.DataFrame(out)

    res = {"n_ca_cases": len(ca), "ca_days": ca["day"].nunique(),
           "regime_counts": d["reg"].value_counts()}
    for col in ["rp30", "r20", "r5", "r1", "cl", "width", "volr", "vol20"]:
        res["ca_" + col] = table(ca, col)
    x = ca.copy(); x["dev"] = x["ex"]
    res["ca_all_mean_ex%"] = 100 * x["ex"].mean(); res["ca_all_t"] = tday(x)
    res["ca_weekday"] = x.groupby("wd")["ex"].agg(["count", "mean"])
    res["ca_by_coin"] = x.groupby("coin")["ex"].agg(["count", "mean"])
    res["ca_corr"] = ca[["rp30", "r20", "r5", "r1", "cl", "width", "volr", "vol20", "ex"]].corr(method="spearman")["ex"]
    return res
