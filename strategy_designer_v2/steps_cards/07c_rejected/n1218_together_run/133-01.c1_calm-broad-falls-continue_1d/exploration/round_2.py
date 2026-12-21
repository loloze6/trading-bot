def explore(data):
    import numpy as np, pandas as pd
    rows = []
    H = [1, 2, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            r3o = O / O.shift(3) - 1
            nvalid = r3o.notna().sum(axis=1)
            share_up = (r3o > 0).sum(axis=1) / nvalid.replace(0, np.nan)
            share_dn = (r3o < 0).sum(axis=1) / nvalid.replace(0, np.nan)
            own3 = c / c.shift(3) - 1
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "own3": own3,
                              "sup": share_up, "sdn": share_dn, "nvalid": nvalid,
                              "agit": b["regime_agitation"].values, "trend": b["regime_trend"].values,
                              "year": ts.dt.year, "day": ts.dt.floor("D")})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D[D["nvalid"] >= 3]
    drift = {h: D[D["pos"] % h == 0][f"f{h}"].mean() for h in H}

    def clt(x, days):
        x = np.asarray(x); n = len(x)
        if n < 3: return np.nan, n, 0
        dev = pd.Series(x - x.mean()).groupby(np.asarray(days)).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return x.mean() / se if se > 0 else np.nan, n, dev.shape[0]

    out = {}
    res = []
    for h in H:
        g = D[(D["pos"] % h == 0) & D[f"f{h}"].notna()].copy()
        g["ex"] = g[f"f{h}"] - drift[h]
        for agit in ["calm", "agitated"]:
            for side, col in [("rise", "sup"), ("fall", "sdn")]:
                s = g[(g["agit"] == agit) & ((g["own3"] > 0) if side == "rise" else (g["own3"] < 0))]
                sgn = 1 if side == "rise" else -1
                for lab, m in [("with>5/6", s[col] > 5/6), ("with 1/2-5/6", (s[col] > 0.5) & (s[col] <= 5/6)), ("with<=1/2", s[col] <= 0.5)]:
                    gg = s[m]
                    cont = gg["ex"] * sgn
                    t, n, nd = clt(cont, gg["day"])
                    res.append([h, agit, side, lab, n, nd, round(cont.mean() * 100, 2), round(t, 2)])
    out["cont_daycluster"] = pd.DataFrame(res, columns=["h", "agit", "own", "breadth", "n", "days", "cont_pct", "t_day"])

    # focus: calm, coin up 3d, others up share>5/6, h=3 and 5: by window, year, coin, trend, own size
    for h in [3, 5]:
        g = D[(D["pos"] % h == 0) & D[f"f{h}"].notna() & (D["agit"] == "calm") & (D["own3"] > 0)].copy()
        g["ex"] = g[f"f{h}"] - drift[h]
        b = g[g["sup"] > 5/6]
        out[f"calm_broadrise_h{h}_by_year"] = b.groupby("year")["ex"].agg(["count", "mean"])
        out[f"calm_broadrise_h{h}_by_coin"] = b.groupby("coin")["ex"].agg(["count", "mean"])
        out[f"calm_broadrise_h{h}_by_trend"] = b.groupby("trend")["ex"].agg(["count", "mean"])
        out[f"calm_broadrise_h{h}_by_win_sign"] = pd.Series({
            "windows": b.groupby("win")["ex"].mean().shape[0],
            "windows_neg": int((b.groupby("win")["ex"].mean() < 0).sum())})
        # grading: share bins and own size
        g["sbin"] = pd.cut(g["sup"], [-0.01, 0.5, 0.7, 0.85, 1.01])
        out[f"calm_rise_h{h}_by_share"] = g.groupby("sbin", observed=True)["ex"].agg(["count", "mean"])
        g["obin"] = pd.qcut(g["own3"], 3, labels=["small", "mid", "big"])
        out[f"calm_rise_h{h}_share_x_own"] = g.assign(broad=g["sup"] > 0.7).groupby(["obin", "broad"], observed=True)["ex"].agg(["count", "mean"])
        corr = np.corrcoef(g["sup"].dropna(), g.loc[g["sup"].notna(), "ex"])[0, 1]
        out[f"calm_rise_h{h}_corr_share_ex"] = round(corr, 3)
    return out
