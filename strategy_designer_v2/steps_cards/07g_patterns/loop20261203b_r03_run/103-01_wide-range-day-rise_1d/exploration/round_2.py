def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    for H in [5, 10]:
        rows = []
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(b) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            cm = np.mean(allr)
            for w, b in wins.items():
                b = b.reset_index(drop=True).copy()
                r1 = b["close"].pct_change()
                b["vol20"] = r1.rolling(20, min_periods=10).std()
                b["vol60"] = r1.rolling(60, min_periods=30).std()
                b["vratio"] = b["vol20"] / b["vol60"]
                b["nearhi"] = b["close"] / b["high"].rolling(20, min_periods=10).max() - 1
                b["rm"] = (b["high"] - b["low"]) / (b["high"] - b["low"]).rolling(20, min_periods=10).mean()
                c = b["close"].values
                for i in range(0, len(b) - H, H):
                    if b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "agitated":
                        rows.append({"coin": coin, "win": w, "ex": c[i + H] / c[i] - 1 - cm,
                                     "vol20": b.loc[i, "vol20"], "vol60": b.loc[i, "vol60"],
                                     "vratio": b.loc[i, "vratio"], "nearhi": b.loc[i, "nearhi"],
                                     "rm": b.loc[i, "rm"], "pos": b.loc[i, "postRebalance_current_allocation"]})
        df = pd.DataFrame(rows)
        res = {}
        for col in ["vol20", "vol60", "vratio", "nearhi", "rm", "pos"]:
            s = df[[col, "ex"]].dropna()
            r, p = stats.spearmanr(s[col], s["ex"])
            res[col] = (round(r, 3), round(p, 4), len(s))
        out[f"spearman_h{H}"] = pd.DataFrame(res, index=["rho", "p", "n"]).T
        for col in ["vol20", "vratio", "nearhi"]:
            per = {}
            for key, g in list(df.groupby("win")) + list(df.groupby("coin")):
                s = g[[col, "ex"]].dropna()
                if len(s) >= 6:
                    per[key] = (round(stats.spearmanr(s[col], s["ex"])[0], 3), len(s))
            out[f"by_group_{col}_h{H}"] = pd.DataFrame(per, index=["rho", "n"]).T
    # book: largest gains/losses days vs regime
    d = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            d.append(t.assign(coin=coin))
    dd = pd.concat(d)
    out["book_ret_stats"] = dd["book_return"].describe()
    return out
