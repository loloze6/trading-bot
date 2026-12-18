def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    coins = list(bars.keys())
    c0 = coins[0]; w0 = list(bars[c0].keys())[0]
    cols = list(bars[c0][w0].columns)
    out["n_cols"] = len(cols)
    out["cols_sample"] = ", ".join([c for c in cols if not c.startswith("other_") and not c.startswith("debug")][:30])
    out["n_other_close"] = sum(c.startswith("other_close_") for c in cols)
    rows = []
    for c in coins:
        for w, b in bars[c].items():
            b = b.copy()
            cl = b["close"].astype(float)
            r = cl.pct_change()
            oc = [k for k in b.columns if k.startswith("other_close_")]
            if oc:
                o = b[oc].astype(float).pct_change()
                om = o.mean(axis=1)
            else:
                om = pd.Series(np.nan, index=b.index)
            nxt = cl.shift(-1) / cl - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": c, "win": w, "r": r.values, "om": om.values, "nxt": nxt.values,
                               "agit": b.get("regime_agitation", pd.Series("?", index=b.index)).values,
                               "trend": b.get("regime_trend", pd.Series("?", index=b.index)).values,
                               "alloc": b.get("postRebalance_current_allocation", pd.Series(np.nan, index=b.index)).astype(float).values,
                               "fc": b.get("forecast", pd.Series(np.nan, index=b.index)).astype(float).values,
                               "dkey": ts.dt.floor("D").astype("int64").values,
                               "wd": ts.dt.weekday.values})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["r", "nxt"])
    D["ex"] = D["nxt"] - D.groupby("coin")["nxt"].transform("mean")
    D["cam"] = D["r"] - D["om"]
    out["n_rows"] = len(D)
    def tday(s, keys):
        g = pd.DataFrame({"v": s.values, "k": keys.values}).groupby("k")["v"].sum()
        n = len(g)
        if n < 3: return (np.nan, n)
        return (g.mean() / (g.std(ddof=1) / np.sqrt(n)) * np.sqrt(1), n)
    def summ(mask, name):
        x = D[mask]
        t, nd = tday(x["ex"], x["dkey"])
        return {"group": name, "cases": len(x), "days": nd, "mean_ex_bp": x["ex"].mean() * 1e4, "t_day": t}
    res = []
    for ag in ["agitated", "calm"]:
        for mk in ["down", "up"]:
            m0 = (D.agit == ag) & ((D.om < 0) if mk == "down" else (D.om >= 0))
            q = D.loc[m0, "cam"].quantile([0.2, 0.8]).values
            res.append(summ(m0 & (D.cam <= q[0]), f"{ag}/{mk}/cam bottom20"))
            res.append(summ(m0 & (D.cam >= q[1]), f"{ag}/{mk}/cam top20"))
            res.append(summ(m0, f"{ag}/{mk}/all"))
    out["cam_by_regime_mkt"] = pd.DataFrame(res)
    # market move quintiles overall
    res = []
    D["omq"] = pd.qcut(D["om"], 5, labels=False, duplicates="drop")
    for q in range(5):
        for ag in ["agitated", "calm"]:
            res.append(summ((D.omq == q) & (D.agit == ag), f"om_q{q}/{ag}"))
    out["market_move_quintile"] = pd.DataFrame(res)
    # own return quintile by trend
    res = []
    D["rq"] = D.groupby("coin")["r"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    for tr in ["rising", "falling", "choppy"]:
        for q in [0, 4]:
            res.append(summ((D.rq == q) & (D.trend == tr), f"{tr}/own r q{q}"))
    out["own_move_by_trend"] = pd.DataFrame(res)
    res = [summ(D.wd == k, f"wd{k}") for k in range(7)]
    out["weekday"] = pd.DataFrame(res)
    # book's positions
    held = D[D.alloc.abs() > 1e-9]
    out["held_share"] = len(held) / len(D)
    out["held_summary"] = pd.DataFrame([summ(D.alloc.abs() > 1e-9, "held"), summ((D.alloc.abs() > 1e-9) & (D.agit == "agitated"), "held agitated")])
    # book daily returns per window
    br = []
    for c in coins:
        for w, d in days[c].items():
            br.append(pd.DataFrame({"win": w, "day": d["day"].astype(str), "br": d["book_return"], "cr": d["coin_return"]}))
    B = pd.concat(br).dropna()
    Bd = B.groupby(["win", "day"])[["br", "cr"]].mean()
    out["book_sharpe"] = Bd.br.mean() / Bd.br.std() * np.sqrt(365)
    out["hold_sharpe"] = Bd.cr.mean() / Bd.cr.std() * np.sqrt(365)
    out["book_by_window"] = Bd.groupby(level=0).agg(mean_bp=("br", lambda s: s.mean() * 1e4), n=("br", "size"))
    return out
