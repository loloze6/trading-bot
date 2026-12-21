def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            down = (o3 < 0).sum(axis=1) / valid.replace(0, np.nan)
            up = (o3 > 0).sum(axis=1) / valid.replace(0, np.nan)
            r3 = c / c.shift(3) - 1
            r1 = c / c.shift(1) - 1
            f5 = c.shift(-5) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "r3": r3, "down": down, "up": up, "f5": f5,
                               "vol": r1.rolling(60).std(),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "year": ts.dt.year, "day": ts.dt.floor("D"), "nvalid": valid})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    drift5 = D[D.pos % 5 == 0].groupby("coin")["f5"].mean()
    usual = D[D.pos % 5 == 0].groupby("coin")["f5"].std()
    D["u5"] = D["f5"] - D["coin"].map(drift5)
    D["str"] = D["u5"] / D["coin"].map(usual)
    G = D[(D.pos % 5 == 0) & D.u5.notna() & D.r3.notna() & D.down.notna()].copy()
    G["sgn"] = np.sign(G["r3"])
    G["agree"] = np.where(G.r3 < 0, G.down, G.up)
    G["r3z"] = G["r3"] / (G["vol"] * np.sqrt(3))

    def ct(g, col="u5"):
        x = g[col] - g[col].mean()
        s = x.groupby(g["day"]).sum()
        n = len(s)
        if n < 3: return np.nan
        se = np.sqrt((s ** 2).sum() * n / (n - 1)) / len(g)
        return g[col].mean() / se

    def summ(g):
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_pct": 100 * g.u5.mean(),
                          "strength": g["str"].mean(), "t_day": ct(g),
                          "n_coins": g.coin.nunique()})
    out = {}
    cf = G[(G.agit == "calm") & (G.sgn < 0)]
    out["calm falls: agreement graded"] = cf.groupby(pd.cut(cf.agree, [-.01, .34, .67, .84, 1.01])).apply(summ)
    out["calm broad falls (agree>.67) by year"] = cf[cf.agree > .67].groupby("year").apply(summ)
    out["calm broad falls by coin"] = cf[cf.agree > .67].groupby("coin").apply(summ)
    chu = G[(G.trend == "choppy") & (G.sgn > 0)]
    out["choppy rises: agreement graded"] = chu.groupby(pd.cut(chu.agree, [-.01, .34, .67, .84, 1.01])).apply(summ)
    out["choppy broad rises by year"] = chu[chu.agree > .67].groupby("year").apply(summ)
    out["choppy broad rises by coin"] = chu[chu.agree > .67].groupby("coin").apply(summ)
    # graded slope: within choppy rises, u5 on agree * r3z (strength)
    s = chu.dropna(subset=["r3z"])
    s = s.assign(x=s.agree * s.r3z)
    lr = stats.linregress(s["x"], s["u5"])
    out["choppy rises slope u5 on agree*r3z"] = f"slope {lr.slope:.4f} t {lr.slope/lr.stderr:.2f} n {len(s)}"
    # all regimes, all falls: lone falls rebound?
    af = G[G.sgn < 0]
    out["all falls by agreement"] = af.groupby(pd.cut(af.agree, [-.01, .34, .67, 1.01])).apply(summ)
    # broad moves pooled both sides, signed reversion, by trend
    G["rev"] = -G["sgn"] * G["u5"]
    br = G[G.agree > .67]
    out["broad moves signed-reversion by trend x agit"] = br.groupby(["trend", "agit"]).apply(
        lambda g: pd.Series({"n": len(g), "rev_pct": 100 * g.rev.mean(), "t_day": ct(g, "rev")}))
    out["n other coins valid (mean)"] = G["nvalid"].groupby(G["year"]).mean()
    return out
