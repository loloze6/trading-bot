def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            vr = v / v.shift(1).rolling(30).mean()
            r1 = c / c.shift(1) - 1
            vol30 = r1.rolling(30).std()
            ts = pd.to_datetime(b["timestamp"], utc=True)
            df = pd.DataFrame({"coin": coin, "w": w, "vr": vr, "r1": r1, "z1": r1 / vol30,
                               "fwd": c.shift(-6) / c - 1,
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "year": ts.dt.year, "day": ts.dt.floor("D"), "i": np.arange(len(b)),
                               "pos": b["postRebalance_current_allocation"].astype(float)})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    G = A[(A["i"] % 6 == 0) & A["fwd"].notna()]
    drift = G.groupby("coin")["fwd"].mean(); usual = G.groupby("coin")["fwd"].std()
    A = A[A["fwd"].notna()].copy()
    A["un"] = A["fwd"] - A["coin"].map(drift)
    A["st"] = A["un"] / A["coin"].map(usual)
    A["cell"] = A["i"] // 6

    def cases(mask):
        E = A[mask]
        return E.groupby(["coin", "w", "cell"]).head(1)

    def summ(g):
        n = len(g)
        if n < 5:
            return pd.Series({"n": n})
        m = g["un"].mean()
        dev = g.groupby("day")["un"].apply(lambda x: (x - m).sum()); D = len(dev)
        se = np.sqrt((dev ** 2).sum() / n ** 2 * D / max(D - 1, 1))
        return pd.Series({"n": n, "days": D, "mean_un%": 100 * m, "t": m / se, "strength": g["st"].mean()})

    out = {}
    down_heavy = (A["r1"] < 0) & (A["vr"] >= 1.5)
    E = cases(down_heavy).copy()
    out["down heavy (vr>=1.5) by agitation"] = E.groupby("agit").apply(summ)
    out["down heavy by trend x agit"] = E.groupby(["trend", "agit"]).apply(summ)
    Ag = E[E["agit"] == "agitated"].copy()
    Ag["vrq"] = pd.qcut(Ag["vr"], 4)
    out["agitated down heavy by vr quartile"] = Ag.groupby("vrq").apply(summ)
    Ag["zq"] = pd.qcut(Ag["z1"], 4)
    out["agitated down heavy by fall size z"] = Ag.groupby("zq").apply(summ)
    out["agitated down heavy by year"] = Ag.groupby("year").apply(summ)
    out["agitated down heavy by coin"] = Ag.groupby("coin").apply(summ)
    Ag["score"] = Ag["vr"] * (-Ag["z1"]).clip(lower=0)
    sl = np.polyfit(Ag["score"].clip(upper=Ag["score"].quantile(0.99)), Ag["un"], 1)
    out["agitated: slope un on vr*fall"] = float(sl[0])
    from scipy import stats
    r = stats.linregress(Ag["score"].clip(upper=Ag["score"].quantile(0.99)), Ag["un"])
    out["agitated: slope t"] = float(r.slope / r.stderr)
    # all agitated down bars, graded by vr (not only heavy)
    D2 = cases((A["r1"] < 0) & (A["agit"] == "agitated")).copy()
    D2["vrq"] = pd.qcut(D2["vr"], 5)
    out["all agitated down bars by vr quintile"] = D2.groupby("vrq").apply(summ)
    # rising calm heavy down
    RC = cases(down_heavy & (A["trend"] == "rising") & (A["agit"] == "calm"))
    out["rising calm down heavy by year"] = RC.groupby("year").apply(summ)
    return out
