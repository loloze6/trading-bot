import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; v = b["volume"].values
            n = len(b)
            ph = pd.Series(h).shift(1).rolling(6).max().values
            vr = (pd.Series(v) / pd.Series(v).shift(1).rolling(30).mean()).values
            rng = (pd.Series(h) - pd.Series(l)).values
            ts = pd.to_datetime(b["timestamp"])
            for t in range(0, n, 3):
                if np.isnan(ph[t]): continue
                rows.append({"coin": coin, "w": int(w[1:]), "day": ts.iloc[t].floor("D"),
                    "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                    "r3": c[t+3]/c[t]-1 if t+3 < n else np.nan,
                    "r6": c[t+6]/c[t]-1 if t+6 < n else np.nan,
                    "brk": (c[t]-ph[t])/ph[t], "pierce": (h[t]-ph[t])/ph[t],
                    "closepos": (c[t]-l[t])/rng[t] if rng[t] > 0 else np.nan,
                    "vr": vr[t]})
    df = pd.DataFrame(rows)
    for col in ("r3", "r6"):
        df["x"+col[1:]] = df[col] - df.groupby("coin")[col].transform("mean")
    def st(s, col="x3"):
        s = s.dropna(subset=[col])
        if len(s) < 10: return {"n": len(s)}
        d = s.groupby("day")[col].sum(); nd = len(d)
        se = np.sqrt(((d - d.mean())**2).sum()/(nd-1) * nd) / len(s)
        m = s[col].mean()
        lo, hi = s[col].quantile([0.01, 0.99])
        wm = s[col].clip(lo, hi).mean()
        return {"n": len(s), "days": nd, "mean%": m*100, "t": m/se, "median%": s[col].median()*100,
                "wins1%mean%": wm*100, "share>0": (s[col] > 0).mean()}
    def tab(g, col="x3"):
        return pd.DataFrame({k: st(s, col) for k, s in g}).T
    res = {}
    br = df[df["brk"] > 0].copy()
    br["vq"] = pd.qcut(br["vr"], 5, labels=False, duplicates="drop")
    res["volq_robust"] = tab(br.groupby("vq"))
    res["volq_noDOGE"] = tab(br[br.coin != "DOGEUSD"].groupby("vq"))
    br["half"] = np.where(br["w"] <= 12, "w1-12", "w13-18")
    res["volq_by_half"] = tab(br.groupby(["half", "vq"]))
    br["dq"] = pd.qcut(br["brk"], 5, labels=False, duplicates="drop")
    br["vhi"] = (br["vq"] >= 3).astype(int); br["dhi"] = (br["dq"] >= 3).astype(int)
    res["vol_x_depth"] = tab(br.groupby(["vhi", "dhi"]))
    res["volq_rising"] = tab(br[br.trend == "rising"].groupby("vq"))
    res["volq_notrising"] = tab(br[br.trend != "rising"].groupby("vq"))
    res["volq_x6"] = tab(br.groupby("vq"), "x6")
    res["corr_vr_x3_spearman"] = br[["vr", "x3"]].corr("spearman").iloc[0, 1]
    res["corr_brk_x3_spearman"] = br[["brk", "x3"]].corr("spearman").iloc[0, 1]
    res["top_volq_by_coin"] = tab(br[br.vq == 4].groupby("coin"))
    return res
