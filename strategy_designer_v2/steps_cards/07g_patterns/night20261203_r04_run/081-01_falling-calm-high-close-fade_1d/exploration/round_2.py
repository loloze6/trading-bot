def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            n = len(b)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            df = pd.DataFrame(index=range(n))
            df["coin"] = coin; df["win"] = w
            df["pos"] = np.arange(n)
            df["fc"] = b["forecast"].values
            df["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            df["tr"] = b["regime_trend"].values; df["ag"] = b["regime_agitation"].values
            rng = (h - l).replace(0, np.nan)
            ret = c.pct_change()
            vol20 = ret.rolling(20).std()
            df["cl"] = ((c - l) / rng).values
            df["r1"] = ret.values
            df["body"] = ((c - o) / rng).values
            df["z1"] = (ret / vol20).values
            df["z5"] = ((c / c.shift(5) - 1) / (vol20 * np.sqrt(5))).values
            df["z20"] = ((c / c.shift(20) - 1) / (vol20 * np.sqrt(20))).values
            df["wrel"] = ((rng / c) / vol20).values
            df["dmax20"] = ((c / c.rolling(20).max() - 1) / vol20).values
            df["dmin20"] = ((c / c.rolling(20).min() - 1) / vol20).values
            df["vrel"] = (b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()).values
            df["f1"] = (c.shift(-1) / c - 1).values
            df["f3"] = (c.shift(-3) / c - 1).values
            df["f5"] = (c.shift(-5) / c - 1).values
            ts = pd.to_datetime(b["timestamp"])
            df["wd"] = ts.dt.weekday.values
            df["year"] = ts.dt.year.values
            df["day"] = ts.dt.floor("D").values
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["r1"].mean()
    d["drift"] = d["coin"].map(drift)
    for hz in (1, 3, 5):
        d[f"s{hz}"] = -(d[f"f{hz}"] - hz * d["drift"])
    fc = d[(d.tr == "falling") & (d.ag == "calm")].copy()
    out = {}
    out["regime counts"] = d.groupby(["tr", "ag"]).size().rename("n")

    def tab(g, col, key):
        x = g.dropna(subset=[col, key])
        q = pd.qcut(x[col], 5, duplicates="drop")
        r = x.groupby(q, observed=True)[key].agg(["mean", "count", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        return r[["mean", "count", "t"]].round(5)

    def clt(x, key):
        x = x.dropna(subset=[key])
        dev = x[key] - x[key].mean()
        g = dev.groupby(x["day"]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / len(x)
        return round(x[key].mean() / se, 3) if se > 0 else np.nan

    for col in ["cl", "body", "z1", "z5", "z20", "wrel", "dmax20", "dmin20", "vrel"]:
        out[f"FC s1 by {col}"] = tab(fc, col, "s1")
    fc3 = fc[fc.pos % 3 == 0]
    for col in ["cl", "z1", "z5", "z20", "dmin20"]:
        out[f"FC s3 grid by {col}"] = tab(fc3, col, "s3")
    sp = {}
    for col in ["cl", "body", "z1", "z5", "z20", "wrel", "dmax20", "dmin20", "vrel"]:
        x = fc.dropna(subset=[col, "s1"])
        r, p = stats.spearmanr(x[col], x["s1"])
        x3 = fc3.dropna(subset=[col, "s3"])
        r3, p3 = stats.spearmanr(x3[col], x3["s3"])
        sp[col] = {"rho1": round(r, 4), "p1": round(p, 4), "rho3": round(r3, 4), "p3": round(p3, 4), "n1": len(x)}
    out["FC spearman"] = pd.DataFrame(sp).T
    # interaction close location x depth
    x = fc.dropna(subset=["cl", "z20", "s1"]).copy()
    x["clt"] = pd.qcut(x["cl"], 3, labels=["low", "mid", "high"])
    x["dt"] = pd.qcut(x["z20"], 3, labels=["deep", "midd", "shallow"])
    out["FC s1 cl x depth"] = x.pivot_table(index="clt", columns="dt", values="s1", aggfunc="mean", observed=True).round(5)
    # clustered t of whole regime short excess and top cl quintile
    out["FC clustered t"] = pd.Series({
        "all s1": clt(fc, "s1"), "n all": len(fc),
        "cl top20 s1": clt(fc[fc.cl >= fc.cl.quantile(0.8)], "s1"),
        "cl bottom20 s1": clt(fc[fc.cl <= fc.cl.quantile(0.2)], "s1"),
        "z1 top20 s1": clt(fc[fc.z1 >= fc.z1.quantile(0.8)], "s1"),
        "z1 bottom20 s1": clt(fc[fc.z1 <= fc.z1.quantile(0.2)], "s1"),
        "dmin20 top20 s3grid": clt(fc3[fc3.dmin20 >= fc3.dmin20.quantile(0.8)], "s3"),
    })
    out["FC s1 by weekday"] = fc.groupby("wd")["s1"].agg(["mean", "count"]).round(5)
    out["FC s1 by year"] = fc.groupby("year")["s1"].agg(["mean", "count"]).round(5)
    out["FC s1 by coin"] = fc.groupby("coin")["s1"].agg(["mean", "count"]).round(5)
    out["FC s1 by window"] = fc.groupby("win")["s1"].agg(["mean", "count"]).round(5)
    return out
