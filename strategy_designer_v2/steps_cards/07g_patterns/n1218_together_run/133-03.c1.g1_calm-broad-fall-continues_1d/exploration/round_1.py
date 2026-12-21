def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float)
            r3 = c / c.shift(3) - 1
            o3 = O / O.shift(3) - 1
            n_av = o3.notna().sum(axis=1)
            sh_dn = (o3 < 0).sum(axis=1) / n_av.replace(0, np.nan)
            sh_up = (o3 > 0).sum(axis=1) / n_av.replace(0, np.nan)
            m3 = o3.mean(axis=1)
            o1 = O / O.shift(1) - 1
            r1 = c / c.shift(1) - 1
            f5 = c.shift(-5) / c - 1
            f2 = c.shift(-2) / c - 1
            f10 = c.shift(-10) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].values,
                               "r3": r3, "sh_dn": sh_dn, "sh_up": sh_up, "m3": m3, "nav": n_av,
                               "f5": f5, "f2": f2, "f10": f10,
                               "agit": b["regime_agitation"].values, "trend": b["regime_trend"].values,
                               "pos": b["postRebalance_current_allocation"].astype(float).values,
                               "pos_i": np.arange(len(b))})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    G = A[A.pos_i % 5 == 0].copy()
    mu = G.groupby("coin")["f5"].mean()
    G["ex5"] = G["f5"] - G["coin"].map(mu)
    G = G.dropna(subset=["r3", "ex5", "m3"])
    G = G[G.nav >= 3]
    G["s"] = np.sign(G.r3)
    G["with"] = np.where(G.s > 0, G.sh_up, G.sh_dn)  # share of others moving same way
    G["sx"] = G.s * G.ex5  # continuation-signed excess
    G["idio"] = G.r3 - G.m3
    sd = G.groupby("coin")["f5"].std()
    G["str"] = G.sx / G["coin"].map(sd)

    def tday(df, col):
        d = df.groupby("ts")[col].apply(lambda x: (x - df[col].mean()).sum())
        n = len(df); m = df[col].mean()
        se = np.sqrt((d ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": df.ts.nunique(), "mean": m, "t": m / se if se else np.nan})

    G["breadth"] = pd.cut(G["with"], [-0.01, 0.35, 0.65, 1.01], labels=["lone", "split", "broad"])
    G["dir"] = np.where(G.s > 0, "up", "down")
    out = {}
    out["cont_by_dir_breadth"] = G.groupby(["dir", "breadth"]).apply(lambda d: tday(d, "sx")).round(4)
    out["cont_by_agit_dir_breadth"] = G[G.agit != "unknown"].groupby(["agit", "dir", "breadth"]).apply(lambda d: tday(d, "sx")).round(4)
    out["cont_by_trend_dir_breadth"] = G[G.trend != "unknown"].groupby(["trend", "dir", "breadth"]).apply(lambda d: tday(d, "sx")).round(4)
    # regression: ex5 on idio and m3
    X = G[["idio", "m3"]].values; y = G.ex5.values
    Xc = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(Xc, y, rcond=None)
    res = y - Xc @ beta
    s2 = (res ** 2).sum() / (len(y) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(Xc.T @ Xc)))
    out["reg_ex5_on_idio_m3"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["const", "idio", "m3"]).round(4)
    for ag in ["calm", "agitated"]:
        H = G[G.agit == ag]
        Xc = np.column_stack([np.ones(len(H)), H[["idio", "m3"]].values]); y = H.ex5.values
        beta, *_ = np.linalg.lstsq(Xc, y, rcond=None); res = y - Xc @ beta
        s2 = (res ** 2).sum() / (len(y) - 3); se = np.sqrt(np.diag(s2 * np.linalg.inv(Xc.T @ Xc)))
        out["reg_" + ag] = pd.DataFrame({"beta": beta, "t": beta / se, "n": len(H)}, index=["const", "idio", "m3"]).round(4)
    # market 3d move quintiles -> coin excess 5d
    G["mq"] = pd.qcut(G.m3, 5, labels=False)
    out["ex5_by_market3d_quintile"] = G.groupby("mq").apply(lambda d: pd.concat([tday(d, "ex5"), pd.Series({"m3": d.m3.mean()})])).round(4)
    G["iq"] = pd.qcut(G.idio, 5, labels=False)
    out["ex5_by_idio_quintile"] = G.groupby("iq").apply(lambda d: pd.concat([tday(d, "ex5"), pd.Series({"idio": d.idio.mean()})])).round(4)
    # book daily
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd = d.copy(); dd["coin"] = coin; dd["w"] = w; D.append(dd)
    D = pd.concat(D)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book_by_weekday_bps"] = (D.groupby("wd")[["book_return", "coin_return"]].mean() * 1e4).round(2)
    out["book_by_year_bps"] = (D.groupby(pd.to_datetime(D["day"]).dt.year)[["book_return", "coin_return"]].mean() * 1e4).round(2)
    return out
