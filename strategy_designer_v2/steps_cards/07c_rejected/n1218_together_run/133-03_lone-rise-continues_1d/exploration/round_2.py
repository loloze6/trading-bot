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
            breadth = (sgn.sum(axis=1) / cnt).rolling(3).mean()
            r3 = c / c.shift(3) - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"], "r3": r3,
                               "breadth": breadth, "fc": b["forecast"].astype(float),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "pos": np.arange(len(b))})
            for h in [5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(sub, col):
        n = len(sub)
        if n < 5: return np.nan
        m = sub[col].mean()
        gs = (sub[col] - m).groupby(sub["ts"]).sum()
        se = np.sqrt((gs ** 2).sum()) / n
        return m / se if se > 0 else np.nan
    def tab(sub, by, col="ex"):
        r = sub.groupby(by, observed=True)[col].agg(["mean", "count"])
        r["t"] = [tday(sub[sub[by] == k] if not isinstance(by, list) else sub[(sub[by[0]] == k[0]) & (sub[by[1]] == k[1])], col) for k in r.index]
        r["days"] = [sub[sub[by] == k]["ts"].nunique() if not isinstance(by, list) else np.nan for k in r.index]
        return r.round(4)
    for h in [5, 10]:
        g = d[d["pos"] % h == 0].dropna(subset=[f"f{h}", "r3", "breadth"]).copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        up = g[g.r3 > 0].copy()
        up["bq"] = pd.qcut(up["breadth"], 5, labels=False, duplicates="drop")
        out[f"h{h} up-moves by breadth quintile"] = tab(up, "bq")
        up["regm"] = up["trend"].astype(str)
        up["lone"] = np.where(up.breadth <= 0, "lone", "broad")
        out[f"h{h} up lone/broad x trend"] = up.groupby(["lone", "regm"])["ex"].agg(["mean", "count"]).round(4)
        if h == 5:
            ri = up[up.trend == "rising"].copy()
            ri["bq"] = pd.qcut(ri["breadth"], 3, labels=False, duplicates="drop")
            out["h5 up in rising, breadth tercile"] = tab(ri, "bq")
            ro = up[up.trend != "rising"].copy()
            ro["bq"] = pd.qcut(ro["breadth"], 3, labels=False, duplicates="drop")
            out["h5 up not rising, breadth tercile"] = tab(ro, "bq")
            out["h5 up corr ex~-breadth (rising / other)"] = f"{ri['ex'].corr(-ri['breadth']):.4f} n={len(ri)}; {ro['ex'].corr(-ro['breadth']):.4f} n={len(ro)}"
            dn = g[g.r3 < 0].copy()
            dn["bq"] = pd.qcut(dn["breadth"], 5, labels=False, duplicates="drop")
            out["h5 down-moves by breadth quintile"] = tab(dn, "bq")
            cs = g[g.fc > 0].copy()
            out["h5 plan cases by trend"] = tab(cs.assign(tr=cs.trend.astype(str)), "tr")
            out["h5 plan cases by agitation"] = tab(cs.assign(ag=cs.agit.astype(str)), "ag")
            up["w"] = up["w"].astype(str)
            out["h5 lone-up rising by window"] = up[(up.lone == "lone") & (up.trend == "rising")].groupby("w")["ex"].agg(["mean", "count"]).round(4)
    return out
