def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20).mean()
            sf = (-r1 / mabs)
            prior5 = (c.shift(1) / c.shift(6) - 1)
            vol5 = r1.rolling(60).std() * np.sqrt(5)
            pd5 = -prior5 / vol5
            rng = (b["high"] - b["low"]).astype(float).replace(0, np.nan)
            cl = (b["close"].astype(float) - b["low"].astype(float)) / rng
            reg = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            for h in (1, 3, 5):
                fwd = (c.shift(-h) / c - 1).values
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h,
                                  "ts": pd.to_datetime(b["timestamp"]).values[idx],
                                  "fwd": fwd[idx], "sf": sf.values[idx],
                                  "pd5": pd5.values[idx], "cl": cl.values[idx],
                                  "reg": reg[idx], "fc": b["forecast"].astype(float).values[idx]})
                rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["fwd"]).reset_index(drop=True)
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D["day"] = D["ts"].dt.floor("D")
    D["year"] = D["ts"].dt.year
    def summ(g):
        n = len(g)
        m = g["ex"].mean()
        s = g.groupby("day")["ex"].sum()
        nd = len(s)
        tday = s.sum() / np.sqrt(((s - s.mean()) ** 2).sum() * nd / max(nd - 1, 1) + 1e-18) * 1.0 if nd > 2 else np.nan
        # clustered t of mean: sum of day sums / sqrt(sum of squared day-sums of deviations)
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        tcl = (m * n) / np.sqrt((dev ** 2).sum()) if nd > 2 else np.nan
        return pd.Series({"n": n, "days": nd, "mean_ex_%": 100 * m, "t_day": tcl,
                          "mean_tot_%": 100 * g["fwd"].mean()})
    out = {}
    R = D[D.reg].copy()
    out["regime_all_h"] = R.groupby("h").apply(summ).round(3)
    R["sfb"] = pd.cut(R["sf"], [-np.inf, -1, 0, 0.5, 1, 1.5, 2, np.inf]).astype(str)
    out["regime_by_sf_h"] = R.groupby(["h", "sfb"]).apply(summ).round(3)
    F = R[R.sf > 0].copy()
    F["prior"] = np.where(F["pd5"] > 0, "prior_fall", "prior_rise")
    out["falls_by_prior_h"] = F.groupby(["h", "prior"]).apply(summ).round(3)
    F["clb"] = pd.cut(F["cl"], [-0.01, 0.25, 0.5, 0.75, 1.01]).astype(str)
    out["falls_by_closeloc_h"] = F.groupby(["h", "clb"]).apply(summ).round(3)
    F["big"] = np.where(F["sf"] > 1.5, "sf>1.5", "sf<=1.5")
    out["falls_big_x_closeloc_h1"] = F[F.h == 1].groupby(["big", "clb"]).apply(summ).round(3)
    out["falls_big_x_prior_h3"] = F[F.h == 3].groupby(["big", "prior"]).apply(summ).round(3)
    cr = {}
    for h, g in F.groupby("h"):
        g = g.dropna(subset=["sf", "pd5", "cl"])
        cr[h] = {"corr_sf": g["ex"].corr(g["sf"]), "corr_pd5": g["ex"].corr(g["pd5"]),
                 "corr_cl": g["ex"].corr(g["cl"]), "corr_fc": g["ex"].corr(g["fc"]), "n": len(g)}
    out["falls_corr"] = pd.DataFrame(cr).T.round(3)
    O = D[~D.reg].copy()
    O["sfb"] = pd.cut(O["sf"], [-np.inf, 0, 1, 2, np.inf]).astype(str)
    out["outside_by_sf_h"] = O.groupby(["h", "sfb"]).apply(summ).round(3)
    B = F[(F.sf > 1)]
    out["falls_sf1_by_coin_h1h3"] = B[B.h.isin([1, 3])].groupby(["h", "coin"]).apply(summ).round(3)
    out["falls_sf1_by_year_h1h3"] = B[B.h.isin([1, 3])].groupby(["h", "year"]).apply(summ).round(3)
    return out
