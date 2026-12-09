def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            ret28 = c / c.shift(28) - 1
            net = (c - c.shift(28)).abs()
            path = c.diff().abs().rolling(28).sum()
            er = net / path
            for h in (7, 14, 28):
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    rows.append(dict(coin=coin, w=w, h=h, ret28=ret28.iloc[i], er=er.iloc[i],
                                     fwd=fwd.iloc[i], trend=b["regime_trend"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    allm = df.dropna(subset=["fwd"]).groupby(["coin", "h"])["fwd"].mean().rename("cm")
    df = df.join(allm, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["cm"]
    d = df.dropna(subset=["ret28", "er", "fwd"]).copy()
    d["sm"] = d["ret28"] * d["er"]
    d["wn"] = d["w"].str[1:].astype(int)
    out = {}
    def summ(g):
        x = g["ex"]
        n = len(x)
        return pd.Series(dict(n=n, mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan))
    def ols(g, cols):
        X = np.column_stack([np.ones(len(g))] + [g[c].values for c in cols])
        y = g["ex"].values
        if len(y) <= len(cols) + 2:
            return {}
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        s2 = res @ res / (len(y) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        o = {"n": len(y)}
        for k, cc in enumerate(cols):
            o["b_" + cc] = beta[k + 1]; o["t_" + cc] = beta[k + 1] / se[k + 1]
        return o
    # both sides, per trend, per h: regression ex on ret28 (continuation slope), and on sm
    reg = []
    for (h, tr), g in d.groupby(["h", "trend"]):
        o = ols(g, ["ret28"]); o2 = ols(g, ["sm"]); o3 = ols(g, ["ret28", "er_s"]) if False else {}
        reg.append(dict(h=h, trend=tr, n=o.get("n"), b_ret=o.get("b_ret28"), t_ret=o.get("t_ret28"),
                        b_sm=o2.get("b_sm"), t_sm=o2.get("t_sm")))
    out["reg_by_trend_both_sides"] = pd.DataFrame(reg).round(4)
    # choppy, down side, partial ret + er
    reg2 = []
    for (h, tr), g in d.groupby(["h", "trend"]):
        gd = g[g.ret28 < 0]
        o = ols(gd, ["ret28", "er"])
        o["h"] = h; o["trend"] = tr
        reg2.append(o)
    out["down_partial_by_trend"] = pd.DataFrame(reg2).round(4)
    ch = d[(d.trend == "choppy") & (d.h == 14)].copy()
    ch["side"] = np.where(ch.ret28 < 0, "down", "up")
    out["choppy14_side_by_agit"] = ch.groupby(["side", "agit"]).apply(summ).round(4)
    chd = ch[ch.side == "down"].copy()
    chd["retq"] = pd.qcut(chd["ret28"], 3, labels=False)
    out["choppy14_down_ret_tercile"] = chd.groupby("retq").apply(summ).round(4)
    chd["erq"] = pd.qcut(chd["er"], 3, labels=False)
    out["choppy14_down_er_tercile"] = chd.groupby("erq").apply(summ).round(4)
    out["choppy14_down_by_coin"] = chd.groupby("coin").apply(summ).round(4)
    out["choppy14_down_by_window"] = chd.groupby("wn").apply(summ).round(4)
    out["choppy14_down_exDOGE"] = summ(chd[chd.coin != "DOGEUSD"]).round(4)
    out["choppy14_up_side"] = summ(ch[ch.side == "up"]).round(4)
    # direction-signed excess (ret28 sign) in choppy at all horizons
    d["sgn_ex"] = np.sign(d["ret28"]) * d["ex"]
    def summ2(g):
        x = g["sgn_ex"]; n = len(x)
        return pd.Series(dict(n=n, mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(n))))
    out["signed_cont_by_h_trend"] = d.groupby(["h", "trend"]).apply(summ2).round(4)
    return out
