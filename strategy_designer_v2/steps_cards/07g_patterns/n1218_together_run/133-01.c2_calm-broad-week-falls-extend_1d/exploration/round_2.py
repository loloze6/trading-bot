def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            ks = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            oc = pd.DataFrame({k: b[f"other_close_{k}"].astype(float) for k in ks})
            o5 = oc / oc.shift(5) - 1
            nval = o5.notna().sum(axis=1)
            med_o5 = o5.median(axis=1)
            down = (o5 < 0).sum(axis=1) / nval.replace(0, np.nan)
            r5 = c / c.shift(5) - 1
            r1 = c / c.shift(1) - 1
            vol = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"], "r5": r5, "med_o5": med_o5,
                               "down": down, "nval": nval, "vol": vol,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for H in (5, 10):
                df[f"f{H}"] = c.shift(-H) / c - 1
                df[f"g{H}"] = (np.arange(len(df)) % H == 0)
            df["pos_in_w"] = np.arange(len(df))
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = pd.to_datetime(A.ts).dt.floor("D")
    A["year"] = pd.to_datetime(A.ts).dt.year
    A["idio"] = (A.r5 - A.med_o5) / (A.vol * np.sqrt(5))
    A["m5"] = A.med_o5 / (A.vol * np.sqrt(5))

    def ct(s, d):
        x = s - s.mean()
        sd = x.groupby(d).sum()
        D = len(sd)
        se = np.sqrt((sd ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return (s.mean() / se if se > 0 else np.nan), D

    res = {}
    for H in (5, 10):
        G = A[A[f"g{H}"] & A[f"f{H}"].notna() & A.idio.notna() & (A.nval >= 3)].copy()
        drift = G.groupby("coin")[f"f{H}"].mean()
        G["ex"] = G[f"f{H}"] - G.coin.map(drift)
        G["ex_s"] = G.ex / (G.vol * np.sqrt(H))
        G["iq"] = pd.qcut(G.idio, 5, labels=False, duplicates="drop")
        out = []
        for k, gg in G.groupby(["agit", "iq"]):
            t, D = ct(gg.ex, gg.day)
            out.append(dict(key=str(k), n=len(gg), days=D, mean=gg.ex.mean(), strength=gg.ex_s.mean(), t=t))
        res[f"H{H}_agit_idioq"] = pd.DataFrame(out)
        Ag = G[G.agit == "agitated"]
        out = []
        for k, gg in Ag.groupby(["trend", "iq"]):
            t, D = ct(gg.ex, gg.day)
            out.append(dict(key=str(k), n=len(gg), days=D, mean=gg.ex.mean(), t=t))
        res[f"H{H}_agitated_trend_idioq"] = pd.DataFrame(out)
        # graded: slope of ex_s on -idio in agitated, t clustered crudely via correlation
        for ag in ("agitated", "calm"):
            S = G[G.agit == ag][["idio", "ex_s"]].dropna()
            r = S.corr().iloc[0, 1]; n = len(S)
            res[f"H{H}_corr_idio_ex_{ag}"] = f"r={r:.3f} n={n} t~{r*np.sqrt((n-2)/(1-r*r)):.2f}"
        # by year, agitated lowest quintile
        out = []
        for k, gg in Ag[Ag.iq == 0].groupby("year"):
            out.append(dict(year=k, n=len(gg), mean=gg.ex.mean()))
        res[f"H{H}_agit_q0_by_year"] = pd.DataFrame(out)
        out = []
        for k, gg in Ag[Ag.iq == 0].groupby("coin"):
            out.append(dict(coin=k, n=len(gg), mean=gg.ex.mean()))
        res[f"H{H}_agit_q0_by_coin"] = pd.DataFrame(out)
    # offset robustness H=10, agitated, lowest-idio fifth threshold from all bars
    thr = A.idio.quantile(0.2)
    out = []
    drift10 = A[A.g10 & A.f10.notna()].groupby("coin").f10.mean()
    A["ex10"] = A.f10 - A.coin.map(drift10)
    for off in range(10):
        S = A[(A.pos_in_w % 10 == off) & (A.agit == "agitated") & (A.idio <= thr) & A.ex10.notna()]
        t, D = ct(S.ex10, S.day)
        out.append(dict(off=off, n=len(S), mean=S.ex10.mean(), t=t))
    res["H10_offsets_agit_lowidio"] = pd.DataFrame(out)
    return res
