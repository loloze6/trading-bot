def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [6, 18, 36]
    rows = []
    stats = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            rs = np.array(rs)
            stats[(coin, h)] = (np.nanmean(rs), np.nanstd(rs, ddof=1))
        for w, df in wins.items():
            c = df["close"].values.astype(float)
            ts = pd.to_datetime(df["timestamp"]).values
            n = len(c)
            up = np.zeros(n, bool); up[1:] = c[1:] > c[:-1]
            run = np.zeros(n, int)
            for i in range(1, n):
                run[i] = run[i - 1] + 1 if up[i] else 0
            tr60 = np.full(n, np.nan)
            tr60[360:] = c[360:] / c[:-360] - 1
            for i in range(2, n):
                if c[i] < c[i - 1] and run[i - 1] >= 1:
                    k = run[i - 1]
                    gain = c[i - 1] / c[i - 1 - k] - 1
                    dbar = c[i] / c[i - 1] - 1
                    rec = dict(coin=coin, w=w, i=i, k=k, gain=gain, dbar=dbar, tr=tr60[i],
                               day=pd.Timestamp(ts[i]).floor("D"), year=pd.Timestamp(ts[i]).year)
                    for h in H:
                        if i + h < n:
                            m, s = stats[(coin, h)]
                            r = c[i + h] / c[i] - 1
                            rec[f"u{h}"] = r - m
                            rec[f"z{h}"] = (r - m) / s
                            rec[f"cell{h}"] = i // h
                    rows.append(rec)
    D = pd.DataFrame(rows)

    def ct(x, day):
        g = pd.DataFrame({"x": x, "d": day}).dropna()
        N = len(g)
        if N < 5: return (np.nan, np.nan, N)
        m = g.x.mean()
        s = g.groupby("d").x.agg(["sum", "count"])
        Dn = len(s)
        se = np.sqrt(Dn / (Dn - 1) * ((s["sum"] - s["count"] * m) ** 2).sum()) / N
        return (m, m / se, N)

    out = {}
    def first_per_cell(h):
        d = D.dropna(subset=[f"u{h}"])
        return d.sort_values("i").groupby(["coin", "w", f"cell{h}"]).head(1)

    res = []
    for h in H:
        d = first_per_cell(h)
        d = d.assign(kb=pd.cut(d.k, [0, 1, 2, 3, 5, 30], labels=["1", "2", "3", "4-5", "6+"]))
        m, t, N = ct(d[f"u{h}"], d.day)
        res.append(dict(h=h, grp="all", mean=m, t=t, n=N))
        for kb, g in d.groupby("kb", observed=True):
            m, t, N = ct(g[f"u{h}"], g.day)
            res.append(dict(h=h, grp="k" + str(kb), mean=m, t=t, n=N))
        # gain quintiles
        d["gq"] = pd.qcut(d.gain, 5, labels=False, duplicates="drop")
        for q, g in d.groupby("gq"):
            m, t, N = ct(g[f"u{h}"], g.day)
            res.append(dict(h=h, grp=f"gainQ{q}", mean=m, t=t, n=N))
        d["trb"] = pd.cut(d.tr, [-10, -0.1, 0.1, 100], labels=["falling", "choppy", "rising"])
        for q, g in d.groupby("trb", observed=True):
            m, t, N = ct(g[f"u{h}"], g.day)
            res.append(dict(h=h, grp=f"trend_{q}", mean=m, t=t, n=N))
        d["dq"] = pd.qcut(d.dbar, 4, labels=False)
        for q, g in d.groupby("dq"):
            m, t, N = ct(g[f"u{h}"], g.day)
            res.append(dict(h=h, grp=f"downbarQ{q}(0=deepest)", mean=m, t=t, n=N))
    out["by_group"] = pd.DataFrame(res).round(5)

    d = first_per_cell(18)
    out["by_coin_18"] = pd.DataFrame([dict(coin=c, **dict(zip(["mean", "t", "n"], ct(g.u18, g.day)))) for c, g in d.groupby("coin")]).round(5)
    out["by_window_18"] = pd.DataFrame([dict(w=c, **dict(zip(["mean", "t", "n"], ct(g.u18, g.day)))) for c, g in d.groupby("w")]).round(5)
    # regression z18 on standardized k and gain
    dd = d.dropna(subset=["z18", "gain"])
    X = np.column_stack([np.ones(len(dd)), (dd.k - dd.k.mean()) / dd.k.std(), (dd.gain - dd.gain.mean()) / dd.gain.std()])
    b, *_ = np.linalg.lstsq(X, dd.z18.values, rcond=None)
    resid = dd.z18.values - X @ b
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * resid.var(ddof=3))
    out["reg_z18_on_k_gain"] = pd.DataFrame({"coef": b, "t": b / se}, index=["const", "k", "gain"]).round(4)
    return out
