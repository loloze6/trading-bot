def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = b[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]].astype(float)
            r5o = oc / oc.shift(5) - 1
            nav = r5o.notna().sum(axis=1)
            r5 = pd.Series(c).pct_change(5)
            sg = np.sign(r5)
            same = (np.sign(r5o).mul(sg, axis=0) > 0).sum(axis=1) / nav.replace(0, np.nan)
            med = r5o.median(axis=1)
            n = len(b)
            for h in (3, 5, 10):
                for t in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=str(b["timestamp"].iloc[t]),
                                     r5=r5.iloc[t], same=same.iloc[t], idio=r5.iloc[t] - med.iloc[t],
                                     nav=nav.iloc[t], agit=b["regime_agitation"].iloc[t],
                                     fwd=c[t + h] / c[t] - 1))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["r5", "same", "idio"])
    d = d[(d["nav"] >= 3) & (d["r5"] != 0)]
    d["cont"] = np.sign(d["r5"]) * d["ex"]          # + = move carries on
    d["icont"] = np.sign(d["idio"]) * d["ex"]       # + = coin's own (relative) move carries on
    d["side"] = np.where(d["r5"] > 0, "rise", "fall")

    def summ(g, col="cont"):
        dd = g.groupby("ts")[col].sum()
        m = g[col].mean()
        se = dd.std(ddof=1) * np.sqrt(len(dd)) / len(g) if len(dd) > 1 else np.nan
        return pd.Series({"n": len(g), "days": len(dd), "mean_%": 100 * m, "t": m / se if se else np.nan})

    d["sbin"] = pd.cut(d["same"], [-0.01, 0.34, 0.67, 1.0], labels=["alone", "split", "broad"])
    out["cont_by_h_sbin_all"] = d.groupby(["h", "sbin"]).apply(summ).round(3)
    out["cont_by_h_sbin_calm"] = d[d["agit"] == "calm"].groupby(["h", "sbin"]).apply(summ).round(3)
    out["cont_by_h_side_sbin_all"] = d.groupby(["h", "side", "sbin"]).apply(summ).round(3)
    # idiosyncratic move: does the coin's move relative to the others' median carry on?
    d["ibin"] = d.groupby("h")["idio"].transform(lambda x: pd.qcut(x.abs(), 3, labels=False, duplicates="drop"))
    out["idio_cont_by_h_absbin_all"] = d.groupby(["h", "ibin"]).apply(lambda g: summ(g, "icont")).round(3)
    out["idio_cont_by_h_agit"] = d.groupby(["h", "agit"]).apply(lambda g: summ(g, "icont")).round(3)
    out["idio_cont_by_coin_h5"] = d[d["h"] == 5].groupby("coin").apply(lambda g: summ(g, "icont")).round(3)
    return out
