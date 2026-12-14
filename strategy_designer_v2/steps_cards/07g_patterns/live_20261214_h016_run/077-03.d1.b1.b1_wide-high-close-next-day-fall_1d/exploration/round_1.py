def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "nxt": c.shift(-1) / c - 1,
                "nxt3": c.shift(-3) / c - 1,
                "r1": r1, "r3": c / c.shift(3) - 1, "r5": c / c.shift(5) - 1, "r10": c / c.shift(10) - 1,
                "r20": c / c.shift(20) - 1,
                "rng": (h - l) / c / vol30,
                "loc": ((c - l) / (h - l)).where(h > l),
                "body": (c - o) / c / vol30,
                "vz": (v / v.rolling(20, min_periods=10).mean()),
                "dist200": c / c.rolling(200, min_periods=1).mean() - 1,
                "hi20": c / h.rolling(20, min_periods=5).max() - 1,
                "lo20": c / l.rolling(20, min_periods=5).min() - 1,
                "vol30": vol30,
                "pos": b["postRebalance_current_allocation"],
                "fc": b["forecast"],
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    allmean = d.groupby("coin")["nxt"].mean()
    d["unus"] = d["nxt"] - d["coin"].map(allmean)
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")].dropna(subset=["nxt"]).copy()
    ca["day"] = ca.ts.dt.floor("D")
    ca["sn"] = -ca["unus"] / ca["vol30"]  # short-side standardized
    out = {}
    out["n_ca_coin_days"] = len(ca)
    out["n_ca_days"] = ca.day.nunique()

    def daycorr(col):
        x = ca.dropna(subset=[col, "sn"])
        # quintile groups, short-direction unusual move
        try:
            q = pd.qcut(x[col], 5, labels=False, duplicates="drop")
        except Exception:
            return None
        g = x.groupby(q).agg(n=("sn", "size"), short_unus=("unus", lambda s: -s.mean()), sn=("sn", "mean"))
        rho, p = stats.spearmanr(x[col], -x["unus"])
        g["rho_all"] = rho; g["p"] = p
        return g
    res = {}
    for col in ["r1", "r3", "r5", "r10", "r20", "rng", "loc", "body", "vz", "dist200", "hi20", "lo20"]:
        x = ca.dropna(subset=[col])
        rho, p = stats.spearmanr(x[col], -x["unus"])
        q = pd.qcut(x[col], 5, labels=False, duplicates="drop")
        gm = x.groupby(q)["unus"].apply(lambda s: -s.mean())
        top = x[q == q.max()]; bot = x[q == q.min()]
        # day-clustered t for top quintile short unusual
        tt = (-top.groupby("day")["unus"].sum())
        t_top = tt.mean() / (tt.std(ddof=1) / np.sqrt(len(tt))) * 1
        bb = (-bot.groupby("day")["unus"].sum())
        t_bot = bb.mean() / (bb.std(ddof=1) / np.sqrt(len(bb)))
        res[col] = {"rho": rho, "p": p, "q1": gm.iloc[0], "q2": gm.iloc[1], "q3": gm.iloc[2], "q4": gm.iloc[3], "q5": gm.iloc[-1], "t_q1": t_bot, "t_q5": t_top}
    out["short_unusual_by_quintile"] = pd.DataFrame(res).T
    ca["wd"] = ca.ts.dt.weekday
    out["by_weekday"] = ca.groupby("wd")["unus"].agg(n="size", short=lambda s: -s.mean(), t=lambda s: -s.mean() / (s.std() / np.sqrt(len(s))))
    ca["yr"] = ca.ts.dt.year
    out["by_year"] = ca.groupby("yr")["unus"].agg(n="size", short=lambda s: -s.mean())
    out["by_coin"] = ca.groupby("coin")["unus"].agg(n="size", short=lambda s: -s.mean())
    # book position relation
    ins = ca[ca.pos.abs() > 1e-6]
    out["in_pos_short_unus"] = pd.Series({"n": len(ins), "mean_gain": (ins.pos * ins.nxt).mean(), "short_unus": -ins.unus.mean()})
    return out
