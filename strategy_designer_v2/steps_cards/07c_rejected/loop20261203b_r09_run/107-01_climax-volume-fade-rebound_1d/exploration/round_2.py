import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    H = [5, 10]
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs)
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            v = df["volume"].astype(float).values
            lo = df["low"].values; c = df["close"].values
            base = pd.Series(v).rolling(20).mean().shift(1).values
            ratio = v / base
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            n = len(df)
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            for t in range(n):
                if not fa[t]:
                    continue
                rec = dict(coin=coin, w=w, t=t, year=yr[t])
                # climax at multiple 1.5 within 1..4 back
                j = None
                for k in range(1, 5):
                    jj = t - k
                    if jj < 0: break
                    if np.isfinite(ratio[jj]) and ratio[jj] >= 1.5:
                        j = jj; break
                rec["has15"] = j is not None
                if j is not None:
                    rec["cratio"] = ratio[j]
                    rec["held"] = bool(np.all(c[j+1:t+1] >= lo[j]))
                    rec["fade"] = np.log(v[j] / np.mean(v[j+1:t+1]))
                    rec["since"] = c[t] / c[j] - 1
                    rec["k"] = t - j
                rec["ret20"] = c[t] / c[t-20] - 1 if t >= 20 else np.nan
                for h in H:
                    if t + h < n:
                        rec[f"r{h}"] = c[t+h] / c[t] - 1 - drift[(coin, h)]
                        rec[f"on{h}"] = (t % h == 0)
                rows.append(rec)
    D = pd.DataFrame(rows)
    def summ(sub, h):
        s = sub[(sub.get(f"on{h}") == True)].dropna(subset=[f"r{h}"])
        x = s[f"r{h}"]
        if len(x) < 3: return pd.Series({"n": len(x)})
        return pd.Series({"n": len(x), "mean%": 100*x.mean(), "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x))), "hit": (x>0).mean()})
    out = {}
    C = D[D.has15 == True].copy()
    NC = D[D.has15 != True]
    tab = []
    for h in H:
        for name, sub in [("fa_all", D), ("no_climax", NC), ("climax1.5", C),
                          ("climax1.5_held", C[C.held == True]), ("climax2_held", C[(C.held == True) & (C.cratio >= 2)]),
                          ("c1.5held_rose", C[(C.held == True) & (C.since > 0)]),
                          ("c1.5held_notrose", C[(C.held == True) & (C.since <= 0)])]:
            r = summ(sub, h); r["h"] = h; r["grp"] = name; tab.append(r)
    out["groups"] = pd.DataFrame(tab)
    Ch = C[C.held == True].copy()
    Ch["fq"] = pd.qcut(Ch["fade"], 3, labels=["low", "mid", "high"])
    Ch["sq"] = pd.qcut(Ch["since"], 3, labels=["fell", "mid", "rose"])
    tab = []
    for h in H:
        for q, sub in Ch.groupby("fq", observed=True):
            r = summ(sub, h); r["h"] = h; r["by"] = "fade_" + q; tab.append(r)
        for q, sub in Ch.groupby("sq", observed=True):
            r = summ(sub, h); r["h"] = h; r["by"] = "since_" + q; tab.append(r)
    out["held15_terc"] = pd.DataFrame(tab)
    tab = []
    for h in H:
        s = Ch[(Ch[f"on{h}"] == True)].dropna(subset=[f"r{h}"])
        for var in ["fade", "since", "cratio"]:
            if len(s) > 5:
                rho = s[[var, f"r{h}"]].corr(method="spearman").iloc[0, 1]
                tab.append({"h": h, "var": var, "n": len(s), "spearman": rho})
    out["held15_corr"] = pd.DataFrame(tab)
    tab = []
    for (coin), sub in Ch.groupby("coin"):
        r = summ(sub, 10); r["key"] = coin; tab.append(r)
    for y, sub in Ch.groupby("year"):
        r = summ(sub, 10); r["key"] = str(y); tab.append(r)
    out["held15_h10_coin_year"] = pd.DataFrame(tab)
    # in fa without climax: 20-day return terciles (what drives the regime's rebound)
    tab = []
    X = D.copy(); X["rq"] = pd.qcut(X["ret20"], 3, labels=["deep", "mid", "shallow"])
    for h in H:
        for q, sub in X.groupby("rq", observed=True):
            r = summ(sub, h); r["h"] = h; r["ret20"] = q; tab.append(r)
    out["fa_ret20_terc"] = pd.DataFrame(tab)
    return out
