def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            ks = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            oc = pd.DataFrame({k: b[f"other_close_{k}"].astype(float) for k in ks})
            o5 = oc / oc.shift(5) - 1
            nval = o5.notna().sum(axis=1)
            down = (o5 < 0).sum(axis=1) / nval.replace(0, np.nan)
            med_o5 = o5.median(axis=1)
            o1 = oc / oc.shift(1) - 1
            r5 = c / c.shift(5) - 1
            r1 = c / c.shift(1) - 1
            vol = r1.rolling(30, min_periods=20).std()
            f10 = c.shift(-H) / c - 1
            f3 = c.shift(-3) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"], "r5": r5, "down": down,
                               "nval": nval, "med_o5": med_o5, "vol": vol, "f10": f10, "f3": f3,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "pos": b["postRebalance_current_allocation"], "fc": b["forecast"]})
            df["grid"] = (np.arange(len(df)) % H == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    g = A[A.grid & A.f10.notna()]
    drift = g.groupby("coin").f10.mean()
    A["ex10"] = A.f10 - A.coin.map(drift)
    G = A[A.grid & A.ex10.notna() & A.r5.notna() & A.down.notna() & (A.nval >= 3)].copy()
    G["day"] = pd.to_datetime(G.ts).dt.floor("D")
    G["side"] = np.where(G.r5 < 0, "down", "up")
    G["with"] = np.where(G.side == "down", G.down, 1 - G.down)
    G["withb"] = pd.cut(G["with"], [-0.01, 0.34, 0.67, 1.01], labels=["alone", "split", "broad"])
    G["sx"] = np.where(G.side == "down", -1, 1) * G.ex10  # continuation positive
    G["idio"] = (G.r5 - G.med_o5) / (G.vol * np.sqrt(5))
    G["idiob"] = pd.qcut(G.idio, 5, labels=False, duplicates="drop")
    G["m5"] = G.med_o5 / (G.vol * np.sqrt(5))
    G["m5b"] = pd.qcut(G.m5, 5, labels=False, duplicates="drop")

    def ct(s, d):
        x = s - s.mean()
        sd = x.groupby(d).sum()
        D = len(sd)
        se = np.sqrt((sd ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return s.mean() / se if se > 0 else np.nan, D

    def summ(df, keys, col):
        out = []
        for k, gg in df.groupby(keys, observed=True):
            t, D = ct(gg[col], gg.day)
            out.append(dict(key=str(k), n=len(gg), days=D, mean=gg[col].mean(), t=t))
        return pd.DataFrame(out)

    res = {}
    res["cont_by_side_with"] = summ(G, ["side", "withb"], "sx")
    res["cont_by_side_with_agit"] = summ(G, ["agit", "side", "withb"], "sx")
    res["ex10_by_idio_quint"] = summ(G, ["idiob"], "ex10")
    res["ex10_by_market5_quint"] = summ(G, ["m5b"], "ex10")
    res["ex10_by_market5_trend"] = summ(G, ["trend", "m5b"], "ex10")
    res["ex10_by_idio_agit"] = summ(G, ["agit", "idiob"], "ex10")
    res["corr_idio_ex10"] = float(G[["idio", "ex10"]].dropna().corr().iloc[0, 1])
    res["corr_m5_ex10"] = float(G[["m5", "ex10"]].dropna().corr().iloc[0, 1])
    res["n_grid"] = len(G)
    # book
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            dd = d.copy(); dd["coin"] = coin
            dd["trend"] = bb["regime_trend"].values[-len(dd):] if len(bb) == len(dd) else np.nan
            dd["agit"] = bb["regime_agitation"].values[-len(dd):] if len(bb) == len(dd) else np.nan
            dd["pos"] = bb["postRebalance_current_allocation"].shift(1).values[-len(dd):] if len(bb) == len(dd) else np.nan
            D.append(dd)
    DD = pd.concat(D, ignore_index=True)
    DD = DD[DD.pos.fillna(0) != 0]
    res["book_by_trend"] = DD.groupby("trend").book_return.agg(["count", "mean", "std"])
    res["book_by_coin"] = DD.groupby("coin").book_return.agg(["count", "mean"])
    return res
