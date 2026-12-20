def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    daily = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            allc = pd.concat([c.rename("self"), O], axis=1)
            d = np.sign(allc.diff())
            n = d.notna().sum(axis=1).replace(0, np.nan)
            br = ((d > 0).sum(axis=1) - (d < 0).sum(axis=1)) / n
            breadth = br.rolling(10).mean()
            lo = np.log(O / O.shift(10))
            own = np.log(c / c.shift(10))
            def top3(r):
                v = r.dropna().values
                if len(v) == 0: return np.nan
                k = int(np.ceil(len(v) / 3))
                return np.sort(v)[-k:].mean()
            lead = lo.apply(top3, axis=1)
            mkt = lo.mean(axis=1)
            gap = lead - own
            rel = own - mkt
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            fwd5 = c.shift(-5) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "ts": ts, "breadth": breadth, "gap": gap,
                               "own10": own, "rel": rel, "mkt10": mkt, "fwd5": fwd5, "r1": r1,
                               "z1": r1 / vol20.shift(1), "vol20": vol20,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            g = df.iloc[::5].copy()
            rows.append(g)
            dd = df.copy(); dd["next1"] = r1.shift(-1); daily.append(dd)
    G = pd.concat(rows).dropna(subset=["fwd5"])
    drift = G.groupby("coin")["fwd5"].mean()
    usual = G.groupby("coin")["fwd5"].std()
    G["ex"] = G["fwd5"] - G["coin"].map(drift)
    G["exs"] = G["ex"] / G["coin"].map(usual)
    def tab(df, key):
        out = []
        for k, s in df.groupby(key, observed=True):
            dsum = s.groupby("ts")["ex"].sum()
            nd = len(dsum)
            t = dsum.mean() / (dsum.std(ddof=1) / np.sqrt(nd)) * 1 if nd > 2 else np.nan
            out.append({"grp": str(k), "n": len(s), "days": nd, "mean_ex%": round(100 * s["ex"].mean(), 3),
                        "strength": round(s["exs"].mean(), 3), "t_day": round(t, 2)})
        return pd.DataFrame(out)
    G2 = G.dropna(subset=["breadth", "gap"]).copy()
    G2["bq"] = pd.qcut(G2["breadth"], 5, labels=False)
    G2["gq"] = pd.qcut(G2["gap"], 3, labels=False)
    G2["bg"] = G2["bq"].astype(str) + "_" + G2["gq"].astype(str)
    G2["relq"] = pd.qcut(G2["rel"], 5, labels=False)
    G2["ownq"] = pd.qcut(G2["own10"], 5, labels=False)
    G2["mktq"] = pd.qcut(G2["mkt10"], 5, labels=False)
    G2["volq"] = G2.groupby("coin")["vol20"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
    G2["reg"] = G2["trend"].astype(str) + "_" + G2["agit"].astype(str)
    G2["ownq_reg"] = G2["trend"].astype(str) + "_" + G2["ownq"].astype(str)
    D = pd.concat(daily).dropna(subset=["next1"])
    D["nx"] = D["next1"] - D["coin"].map(D.groupby("coin")["next1"].mean())
    D["wd"] = D["ts"].dt.weekday
    D["zq"] = pd.cut(D["z1"], [-99, -2, -1, 0, 1, 2, 99])
    def tab1(df, key):
        out = []
        for k, s in df.groupby(key, observed=True):
            dsum = s.groupby("ts")["nx"].sum(); nd = len(dsum)
            out.append({"grp": str(k), "n": len(s), "mean_ex_bp": round(1e4 * s["nx"].mean(), 1),
                        "t_day": round(dsum.mean() / (dsum.std() / np.sqrt(nd)), 2)})
        return pd.DataFrame(out)
    return {"breadth_q x gap_t": tab(G2, "bg"), "breadth_q": tab(G2, "bq"), "rel_to_mkt_q": tab(G2, "relq"),
            "own10_q": tab(G2, "ownq"), "mkt10_q": tab(G2, "mktq"), "vol_tercile": tab(G2, "volq"),
            "regime": tab(G2, "reg"), "trend_x_own10q": tab(G2, "ownq_reg"),
            "weekday_next1": tab1(D, "wd"), "z1_next1": tab1(D, "zq"),
            "breadth_q_edges": pd.Series(pd.qcut(G2["breadth"], 5, retbins=True)[1])}
