def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            o, h, l, c = b.open, b.high, b.low, b.close
            rng = h - l
            base = rng.rolling(20, min_periods=20).mean()
            ts = pd.to_datetime(b.timestamp)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": ts.dt.floor("D"), "year": ts.dt.year,
                "red": (c < o).values,
                "lw": ((np.minimum(o, c) - l) / base).values,
                "body": ((c - o) / base).values,
                "olow": ((o - l) / base).values,
                "clv": ((c - l) / rng.replace(0, np.nan)).values,
                "ra": ((b.regime_trend == "rising") & (b.regime_agitation == "agitated")).values,
            })
            # the strength: body up and no lower shadow under the open: close minus open, minus open-to-low, over base
            df["drive"] = df.body - df.olow
            for H in (1, 2, 3, 5):
                df[f"f{H}"] = (c.shift(-H) / c - 1).values
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    drift = {H: A[A.pos % H == 0].groupby("coin")[f"f{H}"].mean() for H in (1, 2, 3, 5)}

    def meas(sub, H):
        g = sub[(sub.pos % H == 0)].dropna(subset=[f"f{H}"])
        if len(g) < 5:
            return pd.Series({"n": len(g), "mean%": np.nan, "t": np.nan, "days": 0})
        x = g[f"f{H}"] - g.coin.map(drift[H])
        m = x.mean()
        S = (x - m).groupby(g.day.values).sum()
        se = np.sqrt((S ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "mean%": 100 * m, "t": m / se, "days": S.size})

    R = A[A.ra].dropna(subset=["lw", "drive"])
    out = {}
    # graded drive quintiles across horizons
    R = R.assign(dq=pd.qcut(R.drive.rank(method="first"), 4, labels=["q1 weak", "q2", "q3", "q4 strong"]))
    res = {}
    for H in (1, 2, 3, 5):
        for q in ["q1 weak", "q2", "q3", "q4 strong"]:
            res[(H, q)] = meas(R[R.dq == q], H)
    out["drive quartiles"] = pd.DataFrame(res).T.round(3)
    # green day with small lower shadow: robustness by year and coin (H3)
    R = R.assign(lwq=pd.qcut(R.lw.rank(method="first"), 3, labels=["lo", "mid", "hi"]))
    G = R[(~R.red) & (R.lwq == "lo")]
    t = {}
    for y in sorted(G.year.unique()):
        t[("year", y)] = meas(G[G.year == y], 3)
    for cn in G.coin.unique():
        t[("coin", cn)] = meas(G[G.coin == cn], 3)
    for wn in ["w1-6", "w7-12", "w13-18"]:
        lo, hi = {"w1-6": (1, 6), "w7-12": (7, 12), "w13-18": (13, 18)}[wn]
        wi = G.win.str[1:].astype(int)
        t[("wins", wn)] = meas(G[(wi >= lo) & (wi <= hi)], 3)
    out["green small-lw H3 robustness"] = pd.DataFrame(t).T.round(3)
    # red day long shadow at long horizon: decile-like grading of lw on red days
    Rr = R[R.red]
    Rr = Rr.assign(q=pd.qcut(Rr.lw.rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"]))
    s = {}
    for H in (1, 2, 3, 5):
        for q in ["q1", "q2", "q3", "q4"]:
            s[(H, q)] = meas(Rr[Rr.q == q], H)
    out["red days lw quartiles"] = pd.DataFrame(s).T.round(3)
    # spearman drive vs excess per horizon, grid
    sp = {}
    for H in (1, 2, 3, 5):
        g = R[R.pos % H == 0].dropna(subset=[f"f{H}"])
        x = g[f"f{H}"] - g.coin.map(drift[H])
        r, p = stats.spearmanr(g.drive, x)
        sp[H] = pd.Series({"rho": r, "p": p, "n": len(g)})
    out["spearman drive"] = pd.DataFrame(sp).T.round(3)
    return out
