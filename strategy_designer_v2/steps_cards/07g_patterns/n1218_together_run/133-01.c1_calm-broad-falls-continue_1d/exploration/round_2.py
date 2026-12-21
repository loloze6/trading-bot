def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = 5
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            own3 = c / c.shift(3) - 1
            o3 = O / O.shift(3) - 1
            n_av = o3.notna().sum(axis=1)
            down = (o3 < 0).sum(axis=1) / n_av.replace(0, np.nan)
            om3 = o3.median(axis=1)
            fwd = c.shift(-H) / c - 1
            r1 = c.pct_change()
            vol = r1.rolling(30).std()
            ts = pd.to_datetime(b["timestamp"])
            pos = b["postRebalance_current_allocation"].astype(float)
            for i in range(0, len(b), H):
                if pd.isna(fwd.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, own3=own3.iloc[i], down=down.iloc[i], om3=om3.iloc[i],
                                 nav=n_av.iloc[i], fwd=fwd.iloc[i], vol=vol.iloc[i],
                                 trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 year=ts.iloc[i].year, day=ts.iloc[i].normalize()))
    d = pd.DataFrame(rows).dropna(subset=["own3", "down", "fwd", "vol"])
    d = d[d["nav"] >= 3]
    d["drift"] = d.groupby("coin")["fwd"].transform("mean")
    d["sd"] = d.groupby("coin")["fwd"].transform("std")
    d["ex"] = d["fwd"] - d["drift"]
    d["agree"] = np.where(d["own3"] < 0, d["down"], 1 - d["down"])
    d["sgn"] = np.sign(d["own3"])
    d["cont"] = d["ex"] * d["sgn"] / d["sd"]
    d["z3"] = d["own3"] / (d["vol"] * np.sqrt(3))
    def tday(s, sub):
        m = s.mean()
        se = np.sqrt(((sub.assign(v=s - m).groupby("day")["v"].sum()) ** 2).sum()) / len(s)
        return m, (m / se if se > 0 else np.nan), sub["day"].nunique()
    out = {}
    # graded: day-clustered regression of strength-continuation on agreement
    def reg(sub, x, y="cont"):
        sub = sub.dropna(subset=[x, y])
        X = sub[x] - sub[x].mean()
        beta = (X * sub[y]).sum() / (X ** 2).sum()
        e = sub[y] - sub[y].mean() - beta * X
        g = (X * e).groupby(sub["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return dict(beta=beta, t=beta / se, cases=len(sub), days=sub["day"].nunique())
    r = []
    for name, sub in [("all", d), ("down", d[d.own3 < 0]), ("up", d[d.own3 > 0]),
                      ("calm", d[d.ag == "calm"]), ("agitated", d[d.ag == "agitated"])]:
        r.append(dict(grp=name, **reg(sub, "agree")))
    out["slope cont(strength) on agreement"] = pd.DataFrame(r)
    # lone falls: agreement<=0.5 and own fall; graded by own fall size z
    lone_dn = d[(d.own3 < 0) & (d.agree <= 0.5)].copy()
    lone_dn["reb"] = -lone_dn["ex"] / lone_dn["sd"]
    lone_dn["zq"] = pd.qcut(-lone_dn["z3"], 3, labels=["small", "mid", "large"])
    rr = []
    for k, g in lone_dn.groupby("zq", observed=True):
        m, t, n = tday(g["reb"], g); rr.append(dict(grp=k, mean=m, t=t, days=n, cases=len(g)))
    out["lone falls rebound (strength) by fall size"] = pd.DataFrame(rr)
    out["lone falls slope reb on -z3"] = pd.DataFrame([reg(lone_dn.assign(nz=-lone_dn.z3), "nz", "reb")])
    rr = []
    for k, g in lone_dn.groupby("year"):
        m, t, n = tday(g["reb"], g); rr.append(dict(grp=k, mean=m, t=t, days=n, cases=len(g)))
    out["lone falls rebound by year"] = pd.DataFrame(rr)
    rr = []
    for k, g in lone_dn.groupby("coin"):
        m, t, n = tday(g["reb"], g); rr.append(dict(grp=k, mean=m, t=t, days=n, cases=len(g)))
    out["lone falls rebound by coin"] = pd.DataFrame(rr)
    # moderate-breadth continuation by year
    mod = d[(d.agree > 0.5) & (d.agree <= 0.84)]
    rr = []
    for k, g in mod.groupby("year"):
        m, t, n = tday(g["cont"], g); rr.append(dict(grp=k, mean=m, t=t, days=n, cases=len(g)))
    out["moderate breadth continuation by year"] = pd.DataFrame(rr)
    # book: daily returns, largest gains/losses, what precedes
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["w"] = w; dd.append(x)
    D = pd.concat(dd)
    out["book daily mean bps by coin"] = D.groupby("coin")["book_return"].agg(["mean", "count"]).assign(mean=lambda z: z["mean"] * 1e4)
    out["n"] = len(d)
    return out
