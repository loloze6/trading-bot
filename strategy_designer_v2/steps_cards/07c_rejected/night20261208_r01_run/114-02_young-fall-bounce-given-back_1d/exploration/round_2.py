def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            n = len(b)
            age = np.full(n, np.nan); cens = np.zeros(n, bool)
            run = 0; edge = False
            for i in range(n):
                if tr[i] == "falling":
                    if run == 0:
                        edge = (i == 0)
                    run += 1; age[i] = run; cens[i] = edge
                else:
                    run = 0
            s = pd.Series(c)
            r5 = s.pct_change(5).values; r10 = s.pct_change(10).values; r20 = s.pct_change(20).values
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i],
                                     fwd=c[i + h] / c[i] - 1, fall=tr[i] == "falling",
                                     age=age[i], cens=cens[i], r5=r5[i], r10=r10[i], r20=r20[i], ag=ag[i]))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    md = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(md, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]

    def tday(s, d):
        m = s.mean(); n = len(s)
        dev = (s - m).groupby(d).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m / se if se > 0 else np.nan

    def summ(g):
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_fwd=g["fwd"].mean(),
                              mean_ex=g["ex"].mean(), t_ex=tday(g["ex"], g["day"]), up=(g["fwd"] > 0).mean()))
    out = {}
    f = df[df.fall].copy()
    fu = f[~f.cens].copy()
    fu["ageb"] = pd.cut(fu["age"], [0, 10, 20, 40, 80, 1e4], labels=["1-10", "11-20", "21-40", "41-80", ">80"])
    for h in (5, 10, 20):
        out[f"uncens_h{h}_age"] = fu[fu.h == h].groupby("ageb").apply(summ)
    out["cens_vs_uncens_h10"] = f[f.h == 10].groupby("cens").apply(summ)
    for h in (10, 20):
        g = f[(f.h == h) & f.r20.notna()].copy()
        g["r20q"] = pd.qcut(g["r20"], 4, labels=False)
        out[f"fall_h{h}_r20quart"] = g.groupby("r20q").apply(summ)
        out[f"fall_h{h}_r20quart_mean_r20"] = g.groupby("r20q")["r20"].mean()
    g = fu[(fu.h == 10) & fu.r20.notna()].copy()
    g["young"] = np.where(g["age"] <= 30, "young<=30", "older")
    g["r20s"] = np.where(g["r20"] < g["r20"].median(), "deep20", "shallow20")
    out["uncens_h10_young_x_r20"] = g.groupby(["young", "r20s"]).apply(summ)
    yg = fu[(fu.h == 10) & (fu.age <= 30)]
    out["young_h10_by_window"] = yg.groupby("w").apply(summ)
    out["young_h10_by_ag"] = yg.groupby("ag").apply(summ)
    out["young_h10_by_coin"] = yg.groupby("coin").apply(summ)
    gg = fu[(fu.h == 10) & fu.r20.notna()]
    out["corr_ex_r20_uncens"] = float(np.corrcoef(gg["r20"], gg["ex"])[0, 1])
    out["corr_ex_age_uncens"] = float(np.corrcoef(gg["age"], gg["ex"])[0, 1])
    return out
