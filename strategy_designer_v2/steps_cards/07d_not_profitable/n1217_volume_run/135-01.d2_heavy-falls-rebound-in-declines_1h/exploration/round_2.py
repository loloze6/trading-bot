def explore(data):
    import numpy as np, pandas as pd
    out = {}
    H = 48
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(b)
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[:n-H] = c[H:] / c[:n-H] - 1
            cs = pd.Series(c)
            ret24 = cs.pct_change(24).values
            vol = pd.Series(b["volume"].values.astype(float))
            v24 = vol.rolling(24).mean()
            vbase = vol.shift(24).rolling(720).mean()
            vr = (v24 / vbase).replace([np.inf, -np.inf], np.nan).values
            absm = pd.Series(np.abs(ret24)).rolling(720).mean().values
            fz = ret24 / absm
            ts = pd.to_datetime(b["timestamp"])
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            rows.append(pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "fwd": fwd,
                "fc": b["forecast"].values, "alloc": b["postRebalance_current_allocation"].values,
                "inreg": inreg, "ret24": ret24, "vr": vr, "fz": fz, "year": ts.dt.year.values,
                "trend": b["regime_trend"].astype(str).values, "agit": b["regime_agitation"].astype(str).values,
                "day": ts.dt.floor("D").values}))
    A = pd.concat(rows, ignore_index=True)
    G = A[A["pos"] % H == 0].dropna(subset=["fwd"]).copy()
    hold = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(hold)
    Gr = G[G["inreg"]].copy()

    def tday(df, col="ex"):
        s = df.groupby("day")[col].apply(lambda x: (x - df[col].mean()).sum())
        g = len(s)
        if g < 3:
            return np.nan, g
        se = np.sqrt((s ** 2).sum() * g / (g - 1)) / len(df)
        return df[col].mean() / se, g

    def summ(df):
        t, g = tday(df) if len(df) > 3 else (np.nan, 0)
        return pd.Series({"n": len(df), "days": g, "ex": df["ex"].mean(), "tot": df["fwd"].mean(),
                          "win": (df["fwd"] > 0).mean(), "t_ex": t})

    try:
        Ar = A[A["inreg"]]
        out["regime bars: share fc>0, share alloc>0, share ret24<0"] = pd.Series({
            "n": len(Ar), "fc>0": (Ar["fc"] > 0).mean(), "alloc>0": (Ar["alloc"] > 0).mean(),
            "ret24<0": (Ar["ret24"] < 0).mean(), "fc>0 & ret24>=0": ((Ar["fc"] > 0) & (Ar["ret24"] >= 0)).mean()})
    except Exception as e:
        out["e1"] = str(e)[:80]
    try:
        r = {}
        r["regime all"] = summ(Gr)
        r["regime fc>0"] = summ(Gr[Gr["fc"] > 0])
        r["regime fc==0"] = summ(Gr[Gr["fc"] <= 0])
        r["regime fall (ret24<0)"] = summ(Gr[Gr["ret24"] < 0])
        r["regime no fall"] = summ(Gr[Gr["ret24"] >= 0])
        for lo, hi in [(0, 2), (2, 5), (5, 10), (10, 21)]:
            r[f"regime fc {lo}-{hi}"] = summ(Gr[(Gr["fc"] > lo) & (Gr["fc"] <= hi)])
        r["outside regime all"] = summ(G[~G["inreg"]])
        out["grid groups"] = pd.DataFrame(r).T
    except Exception as e:
        out["e2"] = str(e)[:80]
    try:
        f = Gr[Gr["ret24"] < 0].dropna(subset=["fz", "vr"]).copy()
        f["fzq"] = pd.qcut(f["fz"].rank(method="first"), 3, labels=["deep", "mid", "small"])
        f["vrq"] = pd.qcut(f["vr"].rank(method="first"), 3, labels=["vlo", "vmid", "vhi"])
        out["regime falls ex: fall x vol"] = f.pivot_table(index="fzq", columns="vrq", values="ex", aggfunc="mean", observed=False)
        out["regime falls n: fall x vol"] = f.pivot_table(index="fzq", columns="vrq", values="ex", aggfunc="size", observed=False)
        f["prod"] = -f["fz"] * f["vr"]
        f["pq"] = pd.qcut(f["prod"].rank(method="first"), 4, labels=["p1", "p2", "p3", "p4"])
        out["regime falls by fall*vol quartile"] = f.groupby("pq", observed=False).apply(summ)
    except Exception as e:
        out["e3"] = str(e)[:80]
    try:
        g2 = G.dropna(subset=["fz", "vr"]).copy()
        g2["reg"] = g2["trend"] + "_" + g2["agit"]
        thr = g2.loc[g2["ret24"] < 0, "fz"].quantile(0.33)
        vthr = g2["vr"].quantile(0.67)
        g2["sig"] = (g2["fz"] < thr) & (g2["vr"] > vthr)
        out["deep heavy fall vs rest, by regime: ex"] = g2.pivot_table(index="reg", columns="sig", values="ex", aggfunc=["mean", "size"])
    except Exception as e:
        out["e4"] = str(e)[:80]
    try:
        out["regime fc>0 by year"] = Gr[Gr["fc"] > 0].groupby("year").apply(summ)
        out["regime fc==0 by year"] = Gr[Gr["fc"] <= 0].groupby("year").apply(summ)
    except Exception as e:
        out["e5"] = str(e)[:80]
    try:
        T = []
        for coin, wins in data["trades"].items():
            for w, t in wins.items():
                if len(t):
                    T.append(t)
        T = pd.concat(T, ignore_index=True)
        out["trades"] = pd.Series({"n": len(T), "mean_pl": T["profit_loss_percent"].mean(),
            "mean_net": T["net_profit_loss_percent"].mean(), "median_dur_h": T["duration_minutes"].median() / 60,
            "share_le_48h": (T["duration_minutes"] <= 48 * 60).mean()})
    except Exception as e:
        out["e6"] = str(e)[:80]
    return out
