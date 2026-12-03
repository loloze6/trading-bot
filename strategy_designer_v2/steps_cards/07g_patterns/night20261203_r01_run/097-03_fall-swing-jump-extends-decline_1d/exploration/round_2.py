import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    feats = ["closeloc","upwick","r1z","r3z","r10z","dd20high","up_days10","range_z","vol_ratio"]
    for H in [3,5,10]:
        rows = []
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            dr = np.mean(allr) if allr else np.nan
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"]; r = c.pct_change()
                sd20 = r.rolling(20).std()
                rng = (b["high"] - b["low"])
                f = pd.DataFrame({
                    "closeloc": (c - b["low"]) / rng,
                    "upwick": (b["high"] - np.maximum(c, b["open"])) / rng,
                    "r1z": r / sd20,
                    "r3z": (c / c.shift(3) - 1) / (sd20 * np.sqrt(3)),
                    "r10z": (c / c.shift(10) - 1) / (sd20 * np.sqrt(10)),
                    "dd20high": c / c.rolling(20).max() - 1,
                    "up_days10": (r > 0).rolling(10).sum(),
                    "range_z": (rng / c) / sd20,
                    "vol_ratio": b["volume"] / b["volume"].rolling(20).mean(),
                })
                fwd = c.shift(-H) / c - 1
                f["xs"] = -(fwd - dr)
                f["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
                f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
                f["year"] = pd.to_datetime(b["timestamp"]).dt.year
                f["coin"] = coin
                rows.append(f.iloc[np.arange(0, len(f), H)])
        G = pd.concat(rows)
        RA = G[G["ra"] & G["xs"].notna()]
        res = []
        for ft in feats:
            d = RA[[ft, "xs", "coin", "year"]].dropna()
            rho, p = stats.spearmanr(d[ft], d["xs"])
            q = pd.qcut(d[ft].rank(method="first"), 3, labels=False)
            m = d.groupby(q)["xs"].mean()
            tt = stats.ttest_ind(d[q == 2]["xs"], d[q == 0]["xs"], equal_var=False).statistic
            # per-coin and per-year sign consistency of spearman
            sc = d.groupby("coin").apply(lambda x: stats.spearmanr(x[ft], x["xs"])[0] if len(x) > 8 else np.nan)
            sy = d.groupby("year").apply(lambda x: stats.spearmanr(x[ft], x["xs"])[0] if len(x) > 8 else np.nan)
            res.append([ft, len(d), round(rho, 3), round(p, 3)] + list(m.round(4)) + [round(tt, 2),
                        f"{(sc > 0).sum()}/{sc.notna().sum()}", f"{(sy > 0).sum()}/{sy.notna().sum()}"])
        out[f"H{H} RA tercile T1..T3 short excess"] = pd.DataFrame(res, columns=["feat","n","rho","p","T1","T2","T3","tT3mT1","coins+","years+"])
        out[f"H{H} RA mean xs"] = f"n {len(RA)}, mean {RA.xs.mean():.4f}, t {stats.ttest_1samp(RA.xs,0).statistic:.2f}"
    # book's largest losses/gains days: what preceded (RA coin-days)
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w].reset_index(drop=True)
            d = d.copy().reset_index(drop=True)
            c = d["close"]; r = c.pct_change()
            d["r10_prior"] = c.shift(1) / c.shift(11) - 1
            d["coin_ret"] = r
            d["coin"] = coin
            dd.append(d)
    D = pd.concat(dd).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    q = pd.qcut(D["book_return"].rank(method="first"), 10, labels=False)
    out["book active days by decile: coin ret, prior 10d ret"] = D.groupby(q)[["book_return","coin_ret","r10_prior"]].mean().round(4)
    return out
