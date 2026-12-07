def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [5, 10, 20]
    means = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, df in ws.items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    r.append(cl[i + h] / cl[i] - 1)
            means[(c, h)] = np.mean(r) if r else np.nan
    rows = []
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"].values
            n = len(df)
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            past20 = (df["close"] / df["close"].shift(20) - 1).values
            for i in range(0, n, 10):
                if not rc[i]:
                    continue
                rec = {"coin": c, "win": w, "fc": df["forecast"].iloc[i], "past20": past20[i],
                       "year": pd.Timestamp(df["timestamp"].iloc[i]).year}
                for h in H:
                    rec[f"f{h}"] = cl[i + h] / cl[i] - 1 - means[(c, h)] if i + h < n else np.nan
                    rec[f"t{h}"] = cl[i + h] / cl[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    g = pd.DataFrame(rows)
    out = {}
    def ols(d, xs, y):
        d = d[xs + [y]].dropna()
        if len(d) < 12:
            return pd.Series({"n": len(d)})
        X = np.column_stack([np.ones(len(d))] + [d[x].values for x in xs])
        b, *_ = np.linalg.lstsq(X, d[y].values, rcond=None)
        res = d[y].values - X @ b
        s2 = res @ res / (len(d) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        o = {"n": len(d)}
        for k, x in enumerate(xs):
            o[f"b_{x}"] = b[k + 1]; o[f"t_{x}"] = b[k + 1] / se[k + 1]
        return pd.Series(o)
    tab = []
    for h in H:
        s = ols(g, ["fc"], f"f{h}"); s["h"] = h; s["model"] = "fc"; tab.append(s)
        s = ols(g, ["fc", "past20"], f"f{h}"); s["h"] = h; s["model"] = "fc+past20"; tab.append(s)
        s = ols(g, ["past20"], f"f{h}"); s["h"] = h; s["model"] = "past20"; tab.append(s)
    out["models"] = pd.DataFrame(tab)
    out["by_coin_fc_f10"] = g.groupby("coin").apply(lambda d: ols(d, ["fc"], "f10"))
    out["by_year_fc_f10"] = g.groupby("year").apply(lambda d: ols(d, ["fc"], "f10"))
    d = g.dropna(subset=["f10"]).copy()
    d["grp"] = np.where(d["fc"] <= 0, "fc=0", pd.qcut(d["fc"].where(d["fc"] > 0), 3, labels=["low", "mid", "high"]).astype(str))
    out["fc_groups"] = d.groupby("grp").agg(n=("f10", "size"), fc=("fc", "mean"), f10=("f10", "mean"),
                                            t10=("t10", "mean"), f20=("f20", "mean"), past20=("past20", "mean"),
                                            share_up=("t10", lambda x: (x > 0).mean()))
    out["corr_fc_past20"] = float(g[["fc", "past20"]].dropna().corr().iloc[0, 1])
    return out
