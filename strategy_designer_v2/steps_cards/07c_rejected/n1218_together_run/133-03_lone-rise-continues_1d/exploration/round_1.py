def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            allc = pd.concat([c.rename("self")] + [b[k].astype(float) for k in oc], axis=1)
            dr = allc.pct_change()
            sgn = np.sign(dr).where(dr.notna())
            cnt = sgn.notna().sum(axis=1).replace(0, np.nan)
            br1 = sgn.sum(axis=1) / cnt
            breadth = br1.rolling(3).mean()
            r3all = allc / allc.shift(3) - 1
            oth3 = r3all.drop(columns="self").median(axis=1)
            r3 = c / c.shift(3) - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"], "r3": r3,
                               "breadth": breadth, "oth3": oth3, "idio3": r3 - oth3,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "pos": np.arange(len(b))})
            for h in [1, 3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    out = {}
    def tday(sub, col):
        g = sub.groupby("ts")[col].sum()
        n = len(sub)
        if n < 5: return np.nan
        m = sub[col].mean()
        se = np.sqrt(((g - g.mean()*0) ** 2).sum()) / n  # rough
        dev = sub[col] - m
        gs = dev.groupby(sub["ts"]).sum()
        se = np.sqrt((gs ** 2).sum()) / n
        return m / se if se > 0 else np.nan
    for h in [1, 3, 5, 10]:
        g = d[d["pos"] % h == 0].dropna(subset=[f"f{h}", "r3", "breadth"]).copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        g["own"] = np.where(g["r3"] > 0, "up", "down")
        g["mkt"] = pd.cut(g["breadth"], [-1.01, -0.2, 0.2, 1.01], labels=["fell", "split", "rose"])
        res = g.groupby(["own", "mkt"], observed=True)["ex"].agg(["mean", "count"])
        res["t"] = [tday(g[(g.own == o) & (g.mkt == m)], "ex") for o, m in res.index]
        out[f"h{h} own x breadth"] = res.round(4)
        if h == 5:
            gg = g.copy()
            gg["idio_q"] = pd.qcut(gg["idio3"], 5, labels=False)
            r = gg.groupby("idio_q")["ex"].agg(["mean", "count"])
            r["t"] = [tday(gg[gg.idio_q == q], "ex") for q in r.index]
            out["h5 by idio3 quintile"] = r.round(4)
            gg["oth_q"] = pd.qcut(gg["oth3"], 5, labels=False)
            r = gg.groupby("oth_q")["ex"].agg(["mean", "count"])
            r["t"] = [tday(gg[gg.oth_q == q], "ex") for q in r.index]
            out["h5 by others 3d quintile"] = r.round(4)
            lone = gg[(gg.own == "up") & (gg.breadth <= 0)]
            out["h5 lone-up by trend"] = lone.groupby("trend")["ex"].agg(["mean", "count"]).round(4)
            out["h5 lone-up by coin"] = lone.groupby("coin")["ex"].agg(["mean", "count"]).round(4)
            out["h5 lone-up by year"] = lone.groupby("year")["ex"].agg(["mean", "count"]).round(4)
            ld = gg[(gg.own == "down") & (gg.breadth >= 0)]
            out["h5 lone-down by trend"] = ld.groupby("trend")["ex"].agg(["mean", "count"]).round(4)
            out["h5 corr ex~idio3, ex~oth3"] = f"{gg['ex'].corr(gg['idio3']):.4f}, {gg['ex'].corr(gg['oth3']):.4f}, n={len(gg)}"
    return out
