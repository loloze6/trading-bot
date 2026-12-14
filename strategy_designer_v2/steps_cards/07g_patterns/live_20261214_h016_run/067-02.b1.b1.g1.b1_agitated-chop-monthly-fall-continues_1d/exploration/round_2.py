def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []; allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "ret30": c / c.shift(30) - 1,
                "ret60": c / c.shift(60) - 1,
                "ret14": c / c.shift(14) - 1,
                "vol30": r1.rolling(30).std(),
                "dhigh30": c / h.rolling(30).max() - 1,
                "fwd7": c.shift(-7) / c - 1,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "fc": b["forecast"].astype(float),
                "pos": b["postRebalance_current_allocation"].astype(float),
            })
            f["ret30z"] = f["ret30"] / (f["vol30"] * np.sqrt(30))
            f["coin"] = coin; f["w"] = w; f["wn"] = int(w[1:])
            f["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["off"] = np.arange(len(f)) % 7
            allret.append(f.iloc[::7].dropna(subset=["fwd7"])[["coin", "fwd7"]])
            rows.append(f)
    full = pd.concat(rows)
    drift = pd.concat(allret).groupby("coin")["fwd7"].mean()
    full["ex"] = full["fwd7"] - full["coin"].map(drift)
    full["sx"] = -full["ex"]  # short side
    out = {}
    def clus_t(d, col):
        g = d.groupby("day")[col].apply(lambda x: (x - d[col].mean()).sum())
        G = len(g); se = np.sqrt((g ** 2).sum() * G / (G - 1)) / len(d)
        return d[col].mean() / se, G
    res = []
    for off in range(7):
        d = full[(full.off == off) & full.ca].dropna(subset=["fwd7", "ret30"])
        if len(d) < 20: continue
        rho, p = stats.spearmanr(d["ret30"], d["ex"])
        neg = d[d.ret30 < 0]
        rho_n = stats.spearmanr(neg["ret30"], neg["sx"])[0] if len(neg) > 10 else np.nan
        res.append({"off": off, "n": len(d), "rho_ret30_ex": rho, "p": p, "n_neg": len(neg),
                    "sx_neg_mean": neg["sx"].mean(), "rho_negret30_sx": rho_n,
                    "sx_pos_mean": d[d.ret30 >= 0]["sx"].mean()})
    out["ret30_by_grid_offset"] = pd.DataFrame(res)
    d = full[(full.off == 0) & full.ca].dropna(subset=["fwd7", "ret30"]).copy()
    d["q"] = pd.qcut(d["ret30"].rank(method="first"), 4, labels=False)
    out["quartiles_ret30_ca"] = d.groupby("q").agg(n=("ex", "size"), ret30=("ret30", "mean"), ex=("ex", "mean"), sx=("sx", "mean"))
    out["ret30_sign_by_year_ca"] = d.assign(s=np.sign(d.ret30)).groupby(["year", "s"])["ex"].agg(["count", "mean"])
    d["half"] = np.where(d.wn <= 9, "w1-9", "w10-18")
    out["ret30_rho_by_half"] = d.groupby("half").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x.ret30, x.ex)[0]}))
    t, G = clus_t(d[d.ret30 < 0], "sx")
    out["neg_month_sx_t_days"] = f"t {t:.2f}, days {G}"
    res = []
    for ft in ["ret14", "ret60", "ret30z", "dhigh30", "vol30"]:
        x = d.dropna(subset=[ft])
        rho, p = stats.spearmanr(x[ft], x["sx"])
        res.append({"feat": ft, "n": len(x), "rho_vs_sx": rho, "p": p})
    out["other_feats_vs_short"] = pd.DataFrame(res)
    # book's days: where did it lose
    a = full[full.ca & (full.pos < 0)].dropna(subset=["ret30"])
    a = a.copy(); a["r1n"] = a.groupby(["coin", "w"])["fwd7"].shift(0)
    out["book_short_days_by_ret30_q"] = a.assign(q=pd.qcut(a.ret30.rank(method="first"), 3, labels=False)).groupby("q").agg(n=("sx", "size"), ret30=("ret30", "mean"), sx=("sx", "mean"))
    return out
