def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r3 = c / c.shift(3) - 1
            ups = pd.Series(0.0, index=b.index); dns = ups.copy(); cnt = ups.copy()
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col not in b: continue
                oc = pd.to_numeric(b[col], errors="coerce")
                ork = oc / oc.shift(3) - 1
                ok = ork.notna()
                cnt += ok; ups += (ork > 0) & ok; dns += (ork < 0) & ok
            net = (ups - dns) / cnt.replace(0, np.nan)
            fwd = c.shift(-5) / c - 1
            d = pd.DataFrame({"coin": coin, "w": w, "wn": int(w[1:]), "ts": b["timestamp"].astype(str),
                              "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                              "pos": np.arange(len(b)), "r3": r3, "net": net, "fwd": fwd,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(d[d["pos"] % 5 == 0])
    D = pd.concat(rows).dropna(subset=["r3", "net", "fwd"])
    D["drift"] = D.groupby("coin")["fwd"].transform("mean")
    D["unus"] = D["fwd"] - D["drift"]
    D["sgn"] = np.sign(D["r3"]); D = D[D["sgn"] != 0]
    D["cont"] = D["unus"] * D["sgn"]
    D["agree"] = D["sgn"] * D["net"]
    D["half"] = np.where(D["wn"] <= 9, "w1-9", "w10-18")

    def tstat(g, col):
        daily = g.groupby("ts")[col].sum(); n = len(g); nd = len(daily)
        m = g[col].mean()
        se = daily.std(ddof=1) * np.sqrt(nd) / n if nd > 1 else np.nan
        return dict(n=n, days=nd, mean_pct=round(100 * m, 3), t=round(m / se, 2) if se and se > 0 else np.nan)

    res = {}
    # 1) calm, down moves: graded by agreement (downs with net<0)
    calm_down = D[(D["agit"] == "calm") & (D["sgn"] < 0)].copy()
    calm_down["abin"] = pd.cut(calm_down["agree"], [-1.01, 0, 0.5, 0.8, 1.01])
    res["calm down by agree bin"] = pd.DataFrame({str(k): tstat(g, "cont") for k, g in calm_down.groupby("abin", observed=True)}).T
    cdw = calm_down[calm_down["agree"] > 0.34]
    res["calm down-with by half"] = pd.DataFrame({k: tstat(g, "cont") for k, g in cdw.groupby("half")}).T
    res["calm down-with by trend"] = pd.DataFrame({k: tstat(g, "cont") for k, g in cdw.groupby("trend")}).T
    res["calm down-with by coin"] = pd.DataFrame({k: tstat(g, "cont") for k, g in cdw.groupby("coin")}).T
    # 2) breadth alone as signal: unusual signed by -net? use raw unus, by net bin and agitation, clustered
    D["nbin"] = pd.cut(D["net"], [-1.01, -0.6, 0.6, 1.01], labels=["broad down", "mixed", "broad up"])
    res["raw unus by breadth x agit"] = pd.DataFrame({str(k): tstat(g, "unus") for k, g in D.groupby(["agit", "nbin"], observed=True)}).T
    res["raw unus by breadth x half"] = pd.DataFrame({str(k): tstat(g, "unus") for k, g in D.groupby(["half", "nbin"], observed=True)}).T
    # 3) book daily returns by weekday, and in-position
    br = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd[["day", "book_return"]].dropna().copy(); x["coin"] = coin; br.append(x)
    B = pd.concat(br); B["wd"] = pd.to_datetime(B["day"]).dt.dayofweek
    g = B.groupby("wd")["book_return"]
    res["book ret by weekday"] = pd.DataFrame({"n": g.size(), "mean_bps": 1e4 * g.mean(),
                                               "t": g.mean() / (g.std() / np.sqrt(g.size()))})
    return res
