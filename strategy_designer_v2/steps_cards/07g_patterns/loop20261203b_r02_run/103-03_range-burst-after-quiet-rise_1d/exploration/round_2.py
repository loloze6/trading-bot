def explore(data):
    import numpy as np, pandas as pd
    H_list = [3, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        per = {}
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            n = len(b); c = b["close"].values
            for H in H_list:
                f = np.full(n, np.nan); f[:n-H] = c[H:] / c[:n-H] - 1
                b[f"fwd{H}"] = f
            rng = (b["high"] - b["low"]) / b["close"]
            b["rr"] = rng / rng.shift(1).rolling(5).mean()
            b["clpos"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["ret1"] = b["close"].pct_change()
            b["ret10"] = b["close"] / b["close"].shift(10) - 1
            b["pos"] = np.arange(n)
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            per[w] = b
        allb = pd.concat(per.values())
        for H in H_list:
            dr = allb.loc[allb["pos"] % H == 0, f"fwd{H}"].dropna().mean()
            allb[f"ex{H}"] = allb[f"fwd{H}"] - dr
        rows.append(allb)
    df = pd.concat(rows, ignore_index=True)
    cc = df[(df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")].copy()

    def clt(sub, x, y):
        s = sub[[x, y, "day"]].dropna()
        if len(s) < 30: return (np.nan, len(s))
        xm = s[x] - s[x].mean(); ym = s[y] - s[y].mean()
        beta = (xm * ym).sum() / (xm**2).sum()
        e = ym - beta * xm
        z = (xm * e).groupby(s["day"]).sum(); G = len(z)
        se = np.sqrt((z**2).sum() * G / (G - 1)) / (xm**2).sum()
        return (beta / se, len(s))

    out = {}
    # robustness across grid offsets, horizon 5
    r = {}
    for off in range(5):
        g = cc[cc["pos"] % 5 == off]
        r[off] = {"t_rr": clt(g, "rr", "ex5")[0], "t_clpos": clt(g, "clpos", "ex5")[0],
                  "t_ret1": clt(g, "ret1", "ex5")[0], "n": clt(g, "rr", "ex5")[1]}
    out["offsets_h5"] = pd.DataFrame(r).T
    # by horizon, grid 0
    r = {}
    for H in H_list:
        g = cc[cc["pos"] % H == 0]
        r[H] = {"t_rr": clt(g, "rr", f"ex{H}")[0], "t_clpos": clt(g, "clpos", f"ex{H}")[0],
                "t_ret10": clt(g, "ret10", f"ex{H}")[0], "n": clt(g, "rr", f"ex{H}")[1], "mean_ex": g[f"ex{H}"].mean()}
    out["by_horizon"] = pd.DataFrame(r).T
    # clpos terciles x rr terciles, all bars (overlapping, descriptive only) h5
    a = cc.dropna(subset=["rr", "clpos", "ex5"]).copy()
    a["rrq"] = pd.qcut(a["rr"].rank(method="first"), 3, labels=["n", "m", "w"])
    a["cq"] = pd.qcut(a["clpos"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["rr_x_clpos_mean_ex5_allbars"] = a.pivot_table(index="rrq", columns="cq", values="ex5", aggfunc="mean")
    out["rr_x_clpos_count"] = a.pivot_table(index="rrq", columns="cq", values="ex5", aggfunc="count")
    # rr effect by year, grid 0
    g = cc[cc["pos"] % 5 == 0].dropna(subset=["rr", "ex5"])
    out["rr_by_year"] = g.groupby("year").apply(lambda s: pd.Series({"corr": s["rr"].corr(s["ex5"]), "n": len(s)}))
    out["rr_by_coin"] = g.groupby("coin").apply(lambda s: pd.Series({"corr": s["rr"].corr(s["ex5"]), "n": len(s)}))
    # book's largest days in regime
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    D = pd.concat(dd).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    out["book_days_nonzero"] = len(D)
    q = D["book_return"].quantile([0.05, 0.95])
    out["book_top5pct_share_of_sum"] = D.loc[D["book_return"] > q[0.95], "book_return"].sum() / D["book_return"].sum()
    out["book_bottom5pct_share_of_sum"] = D.loc[D["book_return"] < q[0.05], "book_return"].sum() / D["book_return"].sum()
    return out
