def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    base = {}
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allret += list(c[idx + H] / c[idx] - 1)
        base[coin] = np.mean(allret)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            hh = h.rolling(30).max(); ll = l.rolling(30).min()
            f = pd.DataFrame({
                "rp30": (c - ll) / (hh - ll),
                "r20": c / c.shift(20) - 1,
                "r10": c / c.shift(10) - 1,
                "vol20": c.pct_change().rolling(20).std(),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            f["fwd"] = c.shift(-H) / c - 1
            f["reg"] = b["regime_trend"] + " " + b["regime_agitation"]
            f["pos"] = np.arange(len(b)); f["coin"] = coin; f["win"] = w
            f["alloc"] = b["postRebalance_current_allocation"]
            f["nxt"] = c.shift(-1) / c - 1
            f = f[f["fwd"].notna()]
            f["ex"] = f["fwd"] - base[coin]
            f["sc"] = f["r20"] / (f["vol20"] * np.sqrt(20))
            rows.append(f)
    d = pd.concat(rows)
    ca = d[d["reg"] == "choppy agitated"].dropna(subset=["r20", "rp30", "sc"])
    res = {}
    out = []
    for off in range(H):
        x = ca[ca["pos"] % H == off]
        r = {"offset": off, "n": len(x)}
        for col in ["r20", "rp30", "sc", "r10"]:
            rho, p = stats.spearmanr(x[col], x["ex"])
            r["rho_" + col] = rho
        top = x[x["r20"] > x["r20"].median()]["ex"]; bot = x[x["r20"] <= x["r20"].median()]["ex"]
        r["r20_top_minus_bot%"] = 100 * (top.mean() - bot.mean())
        r["t_welch"] = stats.ttest_ind(top, bot, equal_var=False).statistic
        out.append(r)
    res["by_offset"] = pd.DataFrame(out)
    x = ca[ca["pos"] % H == 0].copy()
    x["half"] = np.where(x["r20"] > 0, "r20>0", "r20<=0")
    res["r20_sign_by_year"] = x.groupby(["year", "half"])["ex"].agg(["count", "mean"]).unstack()
    res["r20_sign_by_coin"] = x.groupby(["coin", "half"])["ex"].agg(["count", "mean"]).unstack()
    # book in regime: positions held, next-day return by r20 sign
    y = ca[ca["alloc"].abs() > 0]
    res["held_nextday_bps_by_r20sign"] = y.assign(s=np.where(y["r20"] > 0, "pos", "neg")).groupby("s")["nxt"].agg(["count", "mean"]) 
    return res
