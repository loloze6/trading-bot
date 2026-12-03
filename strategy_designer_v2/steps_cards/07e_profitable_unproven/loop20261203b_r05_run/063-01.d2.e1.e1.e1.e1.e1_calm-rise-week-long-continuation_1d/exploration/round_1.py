def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    fw = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            d = data["days"][coin][w].reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            reg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            pos = b["postRebalance_current_allocation"].fillna(0).values
            nxt = np.r_[c[1:] / c[:-1] - 1, np.nan]
            bv = d["book_value"].values
            bret = np.r_[bv[1:] / bv[:-1] - 1, np.nan] if len(bv) == n else np.full(n, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            lr = np.log(c)
            r1 = np.r_[np.nan, np.diff(lr)]
            vol20 = pd.Series(r1).rolling(20).std().values
            r5 = np.r_[np.full(5, np.nan), lr[5:] - lr[:-5]]
            z1 = r1 / vol20
            z5 = r5 / (vol20 * np.sqrt(5))
            fc = b["forecast"].values
            for t in range(n):
                rows.append((coin, w, ts[t].year, reg[t], pos[t], nxt[t], bret[t], fc[t]))
            for h in [1, 3, 5, 10, 20]:
                for t in range(0, n - h, h):
                    fw.append((coin, w, h, reg[t], fc[t], z1[t], z5[t], c[t + h] / c[t] - 1))
    df = pd.DataFrame(rows, columns=["coin", "w", "year", "reg", "pos", "nxt", "bret", "fc"])
    df = df.dropna(subset=["nxt"])
    # drift per coin daily, all windows
    drift = df.groupby("coin")["nxt"].mean()
    df["drift"] = df["coin"].map(drift)
    r = df[df.reg]
    r = r.assign(mkt=r.pos * r.drift, timing=r.pos * (r.nxt - r.drift), gain=r.pos * r.nxt)
    out["book on regime days: mean gain, mkt part, timing part (bps)"] = (r[["gain", "mkt", "timing", "bret"]].mean() * 1e4).round(2)
    out["mean pos in regime"] = float(r.pos.mean())
    g = r.groupby("coin").agg(n=("gain", "size"), gain_bps=("gain", lambda x: x.mean() * 1e4), mkt_bps=("mkt", lambda x: x.mean() * 1e4), timing_bps=("timing", lambda x: x.mean() * 1e4), hold_bps=("nxt", lambda x: x.mean() * 1e4), possum=("gain", "sum"))
    out["by coin"] = g.round(2)
    gy = r.groupby("year").agg(n=("gain", "size"), gain_bps=("gain", lambda x: x.mean() * 1e4), mkt_bps=("mkt", lambda x: x.mean() * 1e4), timing_bps=("timing", lambda x: x.mean() * 1e4), hold_bps=("nxt", lambda x: x.mean() * 1e4), gsum=("gain", "sum"))
    out["by year"] = gy.round(2)
    gw = r.groupby("w").agg(n=("gain", "size"), gsum=("gain", "sum"), holdsum=("nxt", "sum"))
    out["by window"] = gw.round(3)
    # in-pos vs flat within regime
    r2 = r.assign(inpos=r.pos > 0.01)
    out["regime days in pos vs flat: next return"] = r2.groupby("inpos")["nxt"].agg(["size", "mean", "std"]).assign(mean_bps=lambda x: x["mean"] * 1e4).round(5)
    # forward returns
    F = pd.DataFrame(fw, columns=["coin", "w", "h", "reg", "fc", "z1", "z5", "ret"])
    hd = F.groupby(["coin", "h"])["ret"].mean().rename("hd")
    F = F.join(hd, on=["coin", "h"])
    F["un"] = F.ret - F.hd
    Fr = F[F.reg]
    res = []
    for h, g2 in Fr.groupby("h"):
        for name, m in [("all", g2.fc == g2.fc), ("fc>0", g2.fc > 0), ("fc==0", g2.fc == 0)]:
            x = g2[m]
            res.append((h, name, len(x), x.ret.mean() * 100, x.un.mean() * 100, stats.ttest_1samp(x.un.dropna(), 0).statistic if len(x) > 2 else np.nan))
    out["regime fwd by h: n, total%, unusual%, t"] = pd.DataFrame(res, columns=["h", "grp", "n", "tot", "un", "t"]).round(3)
    res = []
    for h, g2 in Fr.groupby("h"):
        for v in ["z1", "z5"]:
            x = g2.dropna(subset=[v, "un"])
            sl = stats.linregress(x[v], x.un)
            res.append((h, v, len(x), sl.slope * 100, sl.slope / sl.stderr))
            q = pd.qcut(x[v], 3, labels=False)
            for k in range(3):
                res.append((h, v + "_t" + str(k), (q == k).sum(), x.un[q == k].mean() * 100, np.nan))
    out["regime slopes and terciles (un%)"] = pd.DataFrame(res, columns=["h", "var", "n", "val", "t"]).round(3)
    return out
