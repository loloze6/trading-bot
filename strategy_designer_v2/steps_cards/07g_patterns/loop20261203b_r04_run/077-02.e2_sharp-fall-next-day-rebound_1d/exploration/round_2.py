def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (1, 3, 5, 10):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]
            r = c.pct_change(); sd = r.rolling(20).std()
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).astype(int)
            # days since entering regime (within window)
            grp = (inreg != inreg.shift()).cumsum()
            age = inreg.groupby(grp).cumcount() + 1
            clv = (c - lo) / (hi - lo).replace(0, np.nan)
            f = pd.DataFrame({
                "ts": pd.to_datetime(b["timestamp"]), "pos": np.arange(len(b)),
                "inreg": inreg.astype(bool), "age": age,
                "r1z": r / sd, "clv": clv,
                "lowclose_fall": (-(r / sd)).clip(lower=0) * (1 - clv),
                "rangez": ((hi - lo) / c) / sd,
                "r10z": (c / c.shift(10) - 1) / (sd * np.sqrt(10)),
                "alloc": b["postRebalance_current_allocation"],
            })
            for h in (1, 3, 5, 10):
                fr = c.shift(-h) / c - 1
                f[f"y{h}"] = fr - drift[h]; f[f"t{h}"] = fr
                f[f"g{h}"] = (f["pos"] % h == 0)
            f["coin"] = coin; f["win"] = w
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    d = d[d["inreg"]].copy()
    d["day"] = d["ts"].dt.floor("D")
    out = {}
    lvl = []
    for h in (1, 3, 5, 10):
        s = d[d[f"g{h}"]].dropna(subset=[f"y{h}"])
        g = s.groupby("day")[f"y{h}"].apply(lambda x: (x - s[f"y{h}"].mean()).sum())
        t = s[f"y{h}"].mean() / (np.sqrt((g ** 2).sum()) / len(s))
        lvl.append({"h": h, "n": len(s), "days": s["day"].nunique(),
                    "mean_excess%": s[f"y{h}"].mean() * 100, "mean_total%": s[f"t{h}"].mean() * 100, "t_day": t})
    out["regime level excess"] = pd.DataFrame(lvl).round(3)
    summ = []
    for h in (1, 3, 5, 10):
        s = d[d[f"g{h}"]]
        for ft in ["age", "lowclose_fall", "rangez", "r10z"]:
            q = s[[ft, f"y{h}", "day"]].dropna()
            if len(q) < 40: continue
            x = q[ft].values; y = q[f"y{h}"].values; xc = x - x.mean()
            b1 = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
            e = y - y.mean() - b1 * xc
            gg = pd.Series(xc * e).groupby(q["day"].values).sum()
            se = np.sqrt((gg ** 2).sum()) / (xc ** 2).sum()
            qs = pd.qcut(q[ft].rank(method="first"), 4, labels=False)
            m = q.groupby(qs)[f"y{h}"].mean() * 100
            summ.append({"h": h, "feat": ft, "n": len(q), "slope_t": b1 / se,
                         **{f"q{k+1}%": m.get(k, np.nan) for k in range(4)}})
    out["slopes"] = pd.DataFrame(summ).round(3)
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd)
    br = dd.dropna(subset=["book_return"])
    br = br[br["book_return"] != 0]
    out["book nonzero days by window"] = br.groupby("win")["book_return"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(2)
    return out
