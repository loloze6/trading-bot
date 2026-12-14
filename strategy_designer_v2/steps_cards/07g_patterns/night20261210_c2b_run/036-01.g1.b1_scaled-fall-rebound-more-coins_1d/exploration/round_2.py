def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else 0.0
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            b["s1"] = r1 / sd
            b["sdr"] = sd / r1.rolling(90, min_periods=40).std()
            b["dn"] = (r1 < 0).astype(int)
            run = []
            k = 0
            for v in b["dn"].values:
                k = k + 1 if v == 1 else 0
                run.append(k)
            b["downrun"] = run
            b["s2"] = (c / c.shift(2) - 1) / (sd * np.sqrt(2))
            b["fwd"] = c.shift(-H) / c - 1 - drift[coin]
            b["f1"] = c.shift(-1) / c - 1
            b["f13"] = c.shift(-3) / c.shift(-1) - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["alloc"] = b["postRebalance_current_allocation"]
            b["fc"] = b["forecast"]
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    fa = df[df["fa"]]
    g = fa[(fa["pos"] % H == 0)].dropna(subset=["fwd", "s1"])
    out = {}
    # path after down days: day1 vs days 2-3
    d = g[g["s1"] < 0]
    out["down days: n, mean f1, mean f13, mean fwd"] = f"n {len(d)} f1 {d['f1'].mean():.4f} f13 {d['f13'].mean():.4f} fwd {d['fwd'].mean():.4f}"
    u = g[g["s1"] >= 0]
    out["up days: n, mean f1, mean f13, mean fwd"] = f"n {len(u)} f1 {u['f1'].mean():.4f} f13 {u['f13'].mean():.4f} fwd {u['fwd'].mean():.4f}"
    # sdr continuous over all FA grid and on down days
    x = g.dropna(subset=["sdr"])
    out["sdr rho all"] = "rho %.3f p %.3f n %d" % (*stats.spearmanr(x["sdr"], x["fwd"]), len(x))
    lo = x[x["sdr"] < x["sdr"].median()]["fwd"]; hi = x[x["sdr"] >= x["sdr"].median()]["fwd"]
    out["sdr low minus high half"] = "diff %.4f welch t %.2f n %d/%d" % (lo.mean() - hi.mean(), stats.ttest_ind(lo, hi, equal_var=False).statistic, len(lo), len(hi))
    # downrun
    out["by down run length"] = g.groupby(g["downrun"].clip(upper=3))["fwd"].agg(["size", "mean"])
    out["s2 quintile"] = g.dropna(subset=["s2"]).assign(b=lambda z: pd.qcut(z["s2"], 5, labels=False)).groupby("b")["fwd"].agg(["size", "mean"])
    # book: position vs forecast, positions by s1 bucket
    fa2 = fa.dropna(subset=["f1"])
    fa2 = fa2.assign(gain=fa2["alloc"] * fa2["f1"])
    out["gain by alloc>0"] = fa2.groupby(fa2["alloc"] > 0)["gain"].agg(["size", "mean"])
    out["coin f1 in FA by held"] = fa2.groupby(fa2["alloc"] > 0)["f1"].agg(["size", "mean", "std"])
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; tr.append(t)
    T = pd.concat(tr, ignore_index=True)
    T["dur_d"] = T["duration_minutes"] / 1440
    out["trades n, mean net, share win"] = f"n {len(T)} net {T['net_profit_loss_percent'].mean():.3f} win {(T['net_profit_loss_percent']>0).mean():.3f} median dur {T['dur_d'].median():.1f}"
    T["fq"] = pd.qcut(T["entry_forecast"].rank(method="first"), 4, labels=False)
    out["trades by entry forecast quartile"] = T.groupby("fq").agg(fc_lo=("entry_forecast", "min"), fc_hi=("entry_forecast", "max"), n=("net_profit_loss_percent", "size"), net=("net_profit_loss_percent", "mean"))
    T["dq"] = pd.cut(T["dur_d"], [0, 2.5, 4.5, 8, 1e9])
    out["trades by duration"] = T.groupby("dq")["net_profit_loss_percent"].agg(["size", "mean"])
    # book largest days: what preceded
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            dd = dd.copy(); dd["coin"] = coin; dd["prev_coin"] = dd["coin_return"].shift(1); days.append(dd)
    D = pd.concat(days, ignore_index=True).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    q = D["book_return"].quantile([0.05, 0.95])
    out["prev coin return before worst 5% / best 5% book days"] = f"worst {D[D.book_return<=q.iloc[0]]['prev_coin'].mean():.4f} n {(D.book_return<=q.iloc[0]).sum()} best {D[D.book_return>=q.iloc[1]]['prev_coin'].mean():.4f} all {D['prev_coin'].mean():.4f}"
    return out
