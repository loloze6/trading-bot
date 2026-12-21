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
            vol = np.log(c).diff().rolling(30).std() * np.sqrt(3)
            for h in (3, 5):
                fwd = c.shift(-h) / c - 1
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "ts": b["timestamp"].astype(str),
                                  "pos": np.arange(len(b)), "r3": r3, "net": net, "fwd": fwd,
                                  "z": r3 / vol, "trend": b["regime_trend"], "agit": b["regime_agitation"]})
                d = d[d["pos"] % h == 0]
                rows.append(d)
    D = pd.concat(rows).dropna(subset=["r3", "net", "fwd"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["unus"] = D["fwd"] - D["drift"]
    D["sgn"] = np.sign(D["r3"])
    D = D[D["sgn"] != 0]
    D["cont"] = D["unus"] * D["sgn"]          # continuation in own direction
    D["agree"] = D["sgn"] * D["net"]          # +1 moved with market, -1 against
    D["abin"] = pd.cut(D["agree"], [-1.01, -0.34, 0.34, 1.01], labels=["against", "split", "with"])
    D["dir"] = np.where(D["sgn"] > 0, "up", "down")

    def tab(df, keys):
        out = []
        for k, g in df.groupby(keys, observed=True):
            daily = g.groupby("ts")["cont"].sum()
            n_days = len(daily)
            m = g["cont"].mean()
            se = daily.std(ddof=1) * np.sqrt(n_days) / len(g) if n_days > 1 else np.nan
            out.append(dict(key=str(k), n=len(g), days=n_days, mean_pct=round(100 * m, 3),
                            t=round(m / se, 2) if se and se > 0 else np.nan))
        return pd.DataFrame(out)

    res = {}
    for h in (5, 3):
        Dh = D[D["h"] == h]
        res[f"h{h} dir x agree all"] = tab(Dh, ["dir", "abin"])
        res[f"h{h} trend x dir x agree"] = tab(Dh, ["trend", "dir", "abin"])
    D5 = D[D["h"] == 5]
    res["h5 agit x dir x agree"] = tab(D5, ["agit", "dir", "abin"])
    # graded slope: cont on agree, by trend
    sl = []
    for k, g in D5.groupby("trend"):
        x = g["agree"].values; y = g["cont"].values
        r = np.corrcoef(x, y)[0, 1]; n = len(g)
        sl.append(dict(trend=k, n=n, slope=np.polyfit(x, y, 1)[0], corr=r, t=r * np.sqrt((n - 2) / (1 - r * r))))
    res["h5 slope cont~agree by trend"] = pd.DataFrame(sl)
    # big own moves (|z| top tercile) x agree
    D5b = D5.copy(); D5b["zbin"] = pd.qcut(D5b["z"].abs(), 3, labels=["small", "mid", "big"])
    res["h5 size x agree"] = tab(D5b.dropna(subset=["zbin"]), ["zbin", "abin"])
    # market-wide breadth itself: next 5d return of coin by net (not signed)
    D5["nbin"] = pd.cut(D5["net"], [-1.01, -0.6, -0.2, 0.2, 0.6, 1.01])
    g = D5.groupby("nbin", observed=True)["unus"]
    res["h5 raw unusual by net breadth"] = pd.DataFrame({"n": g.size(), "mean_pct": 100 * g.mean(),
                                                         "t": g.mean() / (g.std() / np.sqrt(g.size()))})
    return res
