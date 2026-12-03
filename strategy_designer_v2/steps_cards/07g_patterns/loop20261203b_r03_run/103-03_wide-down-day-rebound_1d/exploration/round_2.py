import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    recs = {5: [], 10: []}
    allg = {5: [], 10: []}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); o = b["open"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            rng = (hi - lo) / c.shift(1)
            b["width"] = rng / rng.rolling(20).mean()
            b["down"] = (c < o).astype(int)
            b["dist_hi20"] = c / hi.rolling(20).max() - 1
            b["ret20"] = c / c.shift(20) - 1
            b["coin"] = coin; b["win"] = w
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for H in (5, 10):
                b["fwd"] = c.shift(-H) / c - 1
                for off in range(H):
                    g = b.iloc[off::H]
                    g = g[g["fwd"].notna()].copy()
                    g["off"] = off
                    if off == 0:
                        allg[H].append(g[["coin", "fwd"]])
                    recs[H].append(g[g["ra"]][["coin", "win", "off", "fwd", "width", "down", "dist_hi20", "ret20"]])
    for H in (5, 10):
        drift = pd.concat(allg[H]).groupby("coin")["fwd"].mean()
        d = pd.concat(recs[H]); d["ex"] = d["fwd"] - d["coin"].map(drift)
        # robustness of dist_hi20 across grid offsets
        rows = {}
        for off, x in d.groupby("off"):
            x = x.dropna(subset=["dist_hi20"])
            r = stats.spearmanr(x["dist_hi20"], x["ex"])
            top = x[x["dist_hi20"] >= x["dist_hi20"].quantile(0.5)]["ex"].mean()
            bot = x[x["dist_hi20"] < x["dist_hi20"].quantile(0.5)]["ex"].mean()
            rw = stats.spearmanr(x["width"], x["ex"])
            dn = x[x["down"] == 1]
            rwd = stats.spearmanr(dn["width"], dn["ex"]) if len(dn) > 5 else None
            rows[off] = {"n": len(x), "rho_dist": r.correlation, "p_dist": r.pvalue, "top_minus_bot": top - bot,
                         "rho_width": rw.correlation, "rho_width_down": rwd.correlation if rwd else np.nan,
                         "n_down": len(dn)}
        out[f"H{H}_by_offset"] = pd.DataFrame(rows).T
        x = d[d["off"] == 0].dropna(subset=["dist_hi20"])
        x["half"] = (x["dist_hi20"] >= x["dist_hi20"].median()).astype(int)
        out[f"H{H}_dist_by_win_half"] = x.groupby(["win", "half"])["ex"].agg(["mean", "count"]).unstack()
        out[f"H{H}_dist_by_coin_half"] = x.groupby(["coin", "half"])["ex"].agg(["mean", "count"]).unstack()
    return out
