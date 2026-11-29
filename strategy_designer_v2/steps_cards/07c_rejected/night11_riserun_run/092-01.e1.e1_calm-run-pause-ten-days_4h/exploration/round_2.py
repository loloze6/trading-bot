def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}
    H = (6, 12, 18, 30)
    for coin, ws in bars.items():
        for h in H:
            g = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                g += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(g), np.std(g, ddof=1))
        for w, df in ws.items():
            c = df["close"].values
            reg = df["regime"].astype(str).values
            ts = pd.to_datetime(df["timestamp"])
            n = len(c)
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            up = np.zeros(n, int)
            for i in range(1, n):
                up[i] = up[i-1] + 1 if c[i] > c[i-1] else 0
            for i in range(32, n):
                if c[i] < c[i-1] and up[i-1] >= 1:
                    k = up[i-1]
                    vol = np.nanstd(r1[max(1, i-180):i])
                    rec = dict(coin=coin, w=w, i=i, run=min(k, 30),
                               gain=c[i-1] / c[i-1-k] - 1, vol=vol,
                               drop=c[i] / c[i-1] - 1,
                               inprof=reg[i] != "chop", day=str(ts.iloc[i].date()),
                               year=ts.iloc[i].year)
                    rec["gz"] = rec["gain"] / (vol * np.sqrt(k)) if vol > 0 else np.nan
                    rec["gv"] = rec["gain"] / vol if vol > 0 else np.nan
                    for h in H:
                        rec["r%d" % h] = c[i+h] / c[i] - 1 if i + h < n else np.nan
                    rows.append(rec)
    ev = pd.DataFrame(rows)
    for h in H:
        ev["u%d" % h] = ev["r%d" % h] - ev["coin"].map(lambda x: drift[(x, h)][0])
    ev["rb"] = pd.cut(ev["run"], [0, 2, 3, 5, 30], labels=["1-2", "3", "4-5", "6+"])

    def summ(sub, h, name):
        sub = sub.dropna(subset=["u%d" % h]).copy()
        sub["cell"] = sub["i"] // h
        sub = sub.sort_values("i").groupby(["coin", "w", "cell"]).head(1)
        if len(sub) < 5:
            return None
        m = sub["u%d" % h].mean()
        dsum = sub.groupby("day")["u%d" % h].sum()
        dcnt = sub.groupby("day")["u%d" % h].count()
        se = np.sqrt(((dsum - dcnt * m) ** 2).sum()) / len(sub)
        return dict(group=name, h=h, cases=len(sub), days=sub["day"].nunique(),
                    unusual=round(m, 4), total=round(sub["r%d" % h].mean(), 4), t=round(m / se, 2))

    out = []
    for h in H:
        for p in (True, False):
            for rb in ["1-2", "3", "4-5", "6+"]:
                r = summ(ev[(ev.inprof == p) & (ev.rb == rb)], h, f"prof={p} run {rb}")
                if r: out.append(r)
    res = {"run x horizon": pd.DataFrame(out)}
    # persistence vs size: within profile, split by gain (vol units) tercile and run
    out2 = []
    s = ev[ev.inprof].copy()
    s["gq"] = pd.qcut(s["gv"], 3, labels=["small", "mid", "big"])
    s["long"] = np.where(s.run >= 4, "run4+", "run<4")
    for h in (12, 18):
        for gq in ["small", "mid", "big"]:
            for L in ["run<4", "run4+"]:
                r = summ(s[(s.gq == gq) & (s.long == L)], h, f"gain {gq} {L}")
                if r: out2.append(r)
    res["gain x run, in profile"] = pd.DataFrame(out2)
    # long runs by coin and year, in profile and all, h=18
    out3 = []
    L = ev[ev.run >= 4]
    for coin in L.coin.unique():
        for p in (True, False):
            r = summ(L[(L.coin == coin) & (L.inprof == p)], 18, f"{coin} run4+ prof={p}")
            if r: out3.append(r)
    for y in sorted(L.year.unique()):
        r = summ(L[(L.year == y) & L.inprof], 18, f"{y} run4+ inprof")
        if r: out3.append(r)
    res["run4+ h18 by coin, year"] = pd.DataFrame(out3)
    # regression of u18 on run and gain (vol units), in profile, overlapping events
    from numpy.linalg import lstsq
    for p in (True, False):
        d = ev[ev.inprof == p].dropna(subset=["u18", "gv"])
        d = d.assign(cell=d.i // 18).sort_values("i").groupby(["coin", "w", "cell"]).head(1)
        X = np.c_[np.ones(len(d)), np.log1p(d.run), d.gv.clip(-10, 10)]
        y = d.u18.values
        b, *_ = lstsq(X, y, rcond=None)
        e = y - X @ b
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(y) - 3)
        res[f"reg u18 prof={p}"] = pd.Series({"b_logrun": b[1], "t_logrun": b[1] / np.sqrt(cov[1, 1]),
                                             "b_gainvol": b[2], "t_gainvol": b[2] / np.sqrt(cov[2, 2]), "n": len(y)})
    return res
