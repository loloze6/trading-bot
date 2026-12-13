def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            vr = v / v.shift(1).rolling(30).mean()
            sma = c.rolling(20).mean()
            s20 = c.pct_change().rolling(20).std()
            d = (c - sma) / sma / s20
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "vr": vr.values, "d": d.values,
                               "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values})
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def day_t(s):
        # cases of one day together: mean per day
        m = s.groupby("day").ex.mean()
        return len(s), m.size, 100 * s.ex.mean(), (m.mean() / (m.std() / np.sqrt(len(m))) if len(m) > 2 else np.nan)
    def day_slope(s, x="dc"):
        m = s.groupby("day")[[x, "ex"]].mean()
        if len(m) < 5: return np.nan, np.nan
        sl = stats.linregress(m[x], m.ex)
        return sl.slope, sl.slope / sl.stderr
    res = []; byc = []; bya = []; byw = []
    for h in (1, 3, 5, 10):
        g = A[A.pos % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(g.groupby("coin")[f"f{h}"].mean())
        R = g[g.trend == "rising"].dropna(subset=["ex", "vr", "d"]).copy()
        R["dc"] = R.d.clip(lower=0)
        for lab, s in [("heavy", R[R.vr > 1]), ("light", R[R.vr <= 1]),
                       ("heavy_noDOGE", R[(R.vr > 1) & (R.coin != "DOGEUSD")]),
                       ("heavy_wins_lt_ex", R[(R.vr > 1)].assign(ex=R.ex.clip(-0.3, 0.3)))]:
            sl, t = day_slope(s)
            res.append({"h": h, "set": lab, "n": len(s), "days": s.day.nunique(), "slope": sl, "t_day": t})
        H = R[R.vr > 1].copy()
        H["top"] = H.d > R.d.quantile(0.5)
        if h in (3, 5):
            for (cn, tp), s in H.groupby(["coin", "top"]):
                n, nd, mu, t = day_t(s); byc.append({"h": h, "coin": cn, "stretched": tp, "n": n, "ex%": mu})
            for (ag, tp), s in H.groupby(["agit", "top"]):
                n, nd, mu, t = day_t(s); bya.append({"h": h, "agit": ag, "stretched": tp, "n": n, "ex%": mu, "t_day": t})
            for tp, s in H.groupby("top"):
                n, nd, mu, t = day_t(s); byw.append({"h": h, "stretched": tp, "n": n, "days": nd, "ex%": mu, "t_day": t,
                                                     "share_pos": (s.ex > 0).mean(), "median%": 100 * s.ex.median()})
            sw = H.groupby("win").apply(lambda s: day_slope(s)[0] if len(s) > 6 else np.nan)
            out[f"h{h}_share_windows_pos_slope"] = f"{(sw > 0).sum()} of {sw.notna().sum()}"
    out["slopes"] = pd.DataFrame(res).round(4)
    out["h3h5_by_coin"] = pd.DataFrame(byc).round(3)
    out["by_agit"] = pd.DataFrame(bya).round(3)
    out["stretched_vs_not"] = pd.DataFrame(byw).round(3)
    return out
