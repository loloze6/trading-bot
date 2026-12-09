def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            ret28 = c / c.shift(28) - 1
            net = (c - c.shift(28)).abs()
            path = c.diff().abs().rolling(28).sum()
            er = net / path
            for h in (7, 14, 28):
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ret28=ret28.iloc[i], er=er.iloc[i],
                                     fwd=fwd.iloc[i], trend=b["regime_trend"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    # coin mean over all windows per h
    allm = df.dropna(subset=["fwd"]).groupby(["coin", "h"])["fwd"].mean().rename("cm")
    df = df.join(allm, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["cm"]
    d = df.dropna(subset=["ret28", "er", "fwd"]).copy()
    d["side"] = np.where(d["ret28"] < 0, "down", "up")
    d["sm"] = d["ret28"] * d["er"]
    out = {}
    # mean excess by side, er tercile within side, horizon
    def summ(g):
        x = g["ex"]
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    d["erq"] = d.groupby(["h", "side"])["er"].transform(lambda s: pd.qcut(s, 3, labels=False))
    out["side_erTercile_h"] = d.groupby(["h", "side", "erq"]).apply(summ).round(4)
    d["retq"] = d.groupby(["h", "side"])["ret28"].transform(lambda s: pd.qcut(s, 3, labels=False))
    out["side_retTercile_h"] = d.groupby(["h", "side", "retq"]).apply(summ).round(4)
    # regressions per h and side: ex on ret28 and er (partial)
    reg = []
    for (h, s), g in d.groupby(["h", "side"]):
        X = np.column_stack([np.ones(len(g)), g["ret28"], g["er"]])
        y = g["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        s2 = res @ res / (len(y) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        reg.append(dict(h=h, side=s, n=len(y), b_ret=beta[1], t_ret=beta[1] / se[1], b_er=beta[2], t_er=beta[2] / se[2]))
    out["reg_ret_er"] = pd.DataFrame(reg).round(4)
    d14 = d[d.h == 14]
    out["down14_by_trend"] = d14[d14.side == "down"].groupby("trend").apply(summ).round(4)
    out["up14_by_trend"] = d14[d14.side == "up"].groupby("trend").apply(summ).round(4)
    out["down14_by_agit"] = d14[d14.side == "down"].groupby("agit").apply(summ).round(4)
    out["down14_by_coin"] = d14[d14.side == "down"].groupby("coin").apply(summ).round(4)
    d14 = d14.copy()
    d14["wn"] = d14["w"].str[1:].astype(int)
    out["down14_by_window"] = d14[d14.side == "down"].groupby("wn").apply(summ).round(4)
    return out
