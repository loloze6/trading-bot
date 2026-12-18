def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            others = [k for k in b.columns if k.startswith("other_close_")]
            oc = b[others].astype(float)
            allc = pd.concat([c.rename("self"), oc], axis=1)
            out_r = {}
            for p in (3, 10, 20):
                rp = allc / allc.shift(p) - 1
                out_r[p] = rp
            r3 = out_r[3]
            mkt3 = r3.mean(axis=1)
            breadth = np.sign(r3).sum(axis=1) / r3.notna().sum(axis=1)
            mkt10 = out_r[10].mean(axis=1)
            mkt20 = out_r[20].mean(axis=1)
            # market 3d move scaled by its own mean abs over past 60
            mscale = mkt3.abs().rolling(60, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r3c": r3["self"], "mkt3": mkt3, "lag": r3["self"] - mkt3,
                "breadth": breadth, "mkt10": mkt10, "mkt20": mkt20,
                "z3": mkt3 / mscale,
                "fwd": c.shift(-H) / c - 1, "r1n": c.shift(-1) / c - 1,
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["reg"] = d["trend"] + "_" + d["agit"]
    grid = d[d["pos"] % H == 0].dropna(subset=["fwd"]).copy()
    drift = grid.groupby("coin")["fwd"].mean()
    usual = grid.groupby("coin")["fwd"].std()
    grid["unus"] = grid["fwd"] - grid["coin"].map(drift)
    grid["strength"] = grid["unus"] / grid["coin"].map(usual)

    def tday(g, col="unus"):
        s = g.groupby("day")[col].sum()
        nd = len(s)
        if nd < 3: return np.nan, nd
        m = g[col].mean()
        # day-clustered: mean of per-case values, se from per-day sums
        se = np.sqrt(((s - g.groupby("day")[col].count() * m) ** 2).sum()) / len(g)
        return m / se if se > 0 else np.nan, nd

    def summ(g):
        t, nd = tday(g)
        return pd.Series({"n": len(g), "days": nd, "mean_unus": g["unus"].mean(), "t_day": t,
                          "strength": g["strength"].mean()})
    out = {}
    ra = grid[grid["reg"] == "rising_agitated"].dropna(subset=["mkt3", "lag"]).copy()
    ra["q_mkt"] = pd.qcut(ra["mkt3"], 4, labels=False)
    out["RA_by_mkt3_quartile"] = ra.groupby("q_mkt").apply(summ)
    ra["lagsign"] = np.where(ra["lag"] < 0, "lag", "lead")
    ra["mktup"] = np.where(ra["mkt3"] > 0, "up", "down")
    out["RA_mktup_x_lag"] = ra.groupby(["mktup", "lagsign"]).apply(summ)
    for v in ["mkt3", "z3", "mkt10", "mkt20", "lag", "breadth"]:
        g = ra.dropna(subset=[v])
        r, _ = stats.spearmanr(g[v], g["unus"])
        out.setdefault("RA_spearman", {})[v] = r
    out["RA_spearman"] = pd.Series(out["RA_spearman"])
    out["RA_by_year"] = ra.groupby("yr").apply(summ)
    out["RA_mktup_by_coin"] = ra[ra["mkt3"] > 0].groupby("coin").apply(summ)
    # same in other regimes: mkt3 up vs down
    g3 = grid.dropna(subset=["mkt3"]).copy()
    g3["mktup"] = np.where(g3["mkt3"] > 0, "up", "down")
    out["all_regimes_mktup"] = g3.groupby(["reg", "mktup"]).apply(summ)
    # weekday next-day returns by regime group and year
    dd = d.dropna(subset=["r1n"]).copy()
    # wd of bar t, return t->t+1 is on weekday wd+1
    dd["wd_next"] = (dd["wd"] + 1) % 7
    def tt(s):
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s)))})
    out["weekday_next_by_year"] = dd.groupby(["wd_next", "yr"])["r1n"].mean().unstack()
    out["weekday_next_by_trend"] = dd.groupby(["trend", "wd_next"])["r1n"].apply(tt).unstack()
    # book: days around largest daily gains/losses
    bk = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; bk.append(x)
    bk = pd.concat(bk); bk["day"] = pd.to_datetime(bk["day"])
    daily = bk.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    act = daily[daily["book_return"] != 0]
    out["book_active_days"] = pd.Series({"n": len(act), "mean": act["book_return"].mean(),
                                         "share_top10_of_sum": act["book_return"].nlargest(10).sum() / act["book_return"].sum(),
                                         "share_bot10_of_sum": act["book_return"].nsmallest(10).sum() / act["book_return"].sum()})
    return out
