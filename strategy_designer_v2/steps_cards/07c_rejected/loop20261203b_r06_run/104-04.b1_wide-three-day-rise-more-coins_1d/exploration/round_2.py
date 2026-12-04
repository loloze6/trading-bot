def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l); mr = rng.rolling(20).mean()
            hh = h.rolling(3).max(); ll = l.rolling(3).min()
            mult = (hh - ll) / mr
            pos3 = (c - ll) / (hh - ll)
            ret3n = (c - c.shift(3)) / mr          # 3-day move in units of usual daily range
            signed = (2 * pos3 - 1) * mult          # range stretch signed by where the close sits
            upleg = (c - ll) / mr                   # distance of close above 3-day low, in usual ranges
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            d = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)), "mult": mult, "pos3": pos3,
                              "ret3n": ret3n, "signed": signed, "upleg": upleg, "ra": ra,
                              "year": pd.to_datetime(b["timestamp"]).dt.year})
            for H in (3, 5, 10):
                d[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for H in (3, 5, 10):
        g = D[D["i"] % H == 0]
        drift = g.groupby("coin")[f"f{H}"].mean()
        D[f"x{H}"] = D[f"f{H}"] - D["coin"].map(drift)
    R = D[D["ra"]].dropna(subset=["mult", "pos3", "ret3n"])
    out = {}
    tab = []
    for var in ("mult", "pos3", "ret3n", "signed", "upleg"):
        for H in (3, 5, 10):
            s = R[R["i"] % H == 0].dropna(subset=[f"x{H}", var])
            q = s[var].rank(pct=True)
            top = s[q > 0.5][f"x{H}"]; bot = s[q <= 0.5][f"x{H}"]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            rho, p = stats.spearmanr(s[var], s[f"x{H}"])
            tab.append({"var": var, "H": H, "n": len(s), "top_x": top.mean(), "bot_x": bot.mean(), "t": t, "rho": rho, "p": p})
    out["predictors"] = pd.DataFrame(tab)
    for var in ("signed", "ret3n"):
        for H in (3, 5):
            s = R[R["i"] % H == 0].dropna(subset=[f"x{H}", var]).copy()
            s["q"] = pd.qcut(s[var].rank(method="first"), 5, labels=False)
            out[f"quintile {var} H{H}"] = s.groupby("q").agg(n=(f"x{H}", "size"), v=(var, "mean"), x=(f"x{H}", "mean"), mult=("mult", "mean"))
    s = R[R["i"] % 3 == 0].dropna(subset=["x3"])
    out["signed H3 by coin"] = s.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g.signed, g.x3).correlation}))
    out["signed H3 by year"] = s.groupby("year").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g.signed, g.x3).correlation}))
    # partial: does mult add to ret3n? regression x3 ~ ret3n + mult (ranks)
    z = s[["x3", "ret3n", "mult", "pos3"]].rank()
    X = np.column_stack([np.ones(len(z)), z.ret3n, z.mult])
    beta, res, *_ = np.linalg.lstsq(X, z.x3, rcond=None)
    e = z.x3 - X @ beta; s2 = (e**2).sum() / (len(z) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["rank reg H3 x3~ret3n+mult t"] = pd.Series(beta / se, index=["const", "ret3n", "mult"])
    # among up3 only: pos3 x mult
    u = R[(R["i"] % 5 == 0)].dropna(subset=["x5"])
    u = u[u.ret3n > 0]
    out["up3 pos3 tercile H5"] = u.assign(qp=pd.qcut(u.pos3.rank(method="first"), 3, labels=False)).groupby("qp").agg(n=("x5", "size"), pos3=("pos3", "mean"), x5=("x5", "mean"), mult=("mult", "mean"))
    return out
