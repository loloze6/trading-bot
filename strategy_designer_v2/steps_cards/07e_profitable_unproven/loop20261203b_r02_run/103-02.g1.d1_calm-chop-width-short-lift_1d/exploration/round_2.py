def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    out = {}
    res = []; persplit = []
    for h in [2, 3, 5]:
        recs = []
        for coin, wd in bars.items():
            hr = []
            for win, b in wd.items():
                c = b["close"].reset_index(drop=True)
                hr.append((c.shift(-h) / c - 1).iloc[::h])
            mu = pd.concat(hr).dropna().mean()
            sd = pd.concat(hr).dropna().std()
            for win, b in wd.items():
                b = b.reset_index(drop=True)
                rng = b["high"] - b["low"]
                ratio = rng / rng.rolling(20, min_periods=20).mean() - 1
                clv = (b["close"] - b["low"]) / rng.replace(0, np.nan)
                body = (b["close"] - b["open"]) / rng.replace(0, np.nan)
                f = b["close"].shift(-h) / b["close"] - 1
                reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
                idx = np.arange(0, len(b), h)
                g = pd.DataFrame({"ex": (f - mu).iloc[idx], "str": ((f - mu) / sd).iloc[idx],
                                  "ratio": ratio.iloc[idx], "clv": clv.iloc[idx], "body": body.iloc[idx],
                                  "reg": reg.iloc[idx], "win": win, "coin": coin,
                                  "ts": pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx]})
                recs.append(g[g.reg].dropna())
        G = pd.concat(recs)
        W = G[G.ratio > 0].copy()
        W["clvbin"] = pd.cut(W.clv, [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
        for bn, s in W.groupby("clvbin", observed=True):
            res.append({"h": h, "grp": f"wide_clv_{bn}", "n": len(s), "ex_bps": s.ex.mean()*1e4,
                        "t": s.ex.mean()/s.ex.std()*np.sqrt(len(s)), "str": s.str.mean()})
        N = G[G.ratio <= 0].copy()
        N["clvbin"] = pd.cut(N.clv, [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
        for bn, s in N.groupby("clvbin", observed=True):
            res.append({"h": h, "grp": f"narrow_clv_{bn}", "n": len(s), "ex_bps": s.ex.mean()*1e4,
                        "t": s.ex.mean()/s.ex.std()*np.sqrt(len(s)), "str": s.str.mean()})
        # graded score: width excess x (1-clv), wide only
        W["score"] = W.ratio * (1 - W.clv)
        res.append({"h": h, "grp": "rho_score_ex_wide", "n": len(W), "ex_bps": np.nan,
                    "t": stats.spearmanr(W.score, W.ex)[0], "str": np.nan})
        res.append({"h": h, "grp": "rho_clv_ex_wide", "n": len(W), "ex_bps": np.nan,
                    "t": stats.spearmanr(W.clv, W.ex)[0], "str": np.nan})
        res.append({"h": h, "grp": "rho_clv_ex_all", "n": len(G), "ex_bps": np.nan,
                    "t": stats.spearmanr(G.clv, G.ex)[0], "str": np.nan})
        # day-clustered t for wide low-close
        s = W[W.clv < 0.5]
        dd = s.groupby("ts").ex.sum()
        res.append({"h": h, "grp": "wide_lowerhalf_dayclust", "n": len(dd), "ex_bps": s.ex.mean()*1e4,
                    "t": s.ex.mean()*len(s)/np.sqrt((( (s.ex - s.ex.mean()).groupby(s.ts).sum())**2).sum()),
                    "str": s.str.mean()})
        if h == 2:
            for (k, v), ss in [((k, "win"), q) for k, q in s.groupby("win")] + [((k, "coin"), q) for k, q in s.groupby("coin")]:
                persplit.append({"key": k, "by": v, "n": len(ss), "ex_bps": ss.ex.mean()*1e4})
    out["clv"] = pd.DataFrame(res)
    out["wide_low_h2_split"] = pd.DataFrame(persplit)
    # book: gross gain by whether the bar's day closed up/down while in a position
    rows = []
    for coin, wd in bars.items():
        for win, b in wd.items():
            b = b.reset_index(drop=True)
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            nxt = b["close"].shift(-1) / b["close"] - 1
            a = b["postRebalance_current_allocation"].fillna(0)
            entry = (b["previous_allocation"].fillna(0) == 0) & (a > 0)
            rng = b["high"] - b["low"]
            clv = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            # entry day's clv carried over the holding
            ecl = clv.where(entry).ffill().where(a > 0)
            d = pd.DataFrame({"g": a * nxt, "ecl": ecl, "reg": reg, "a": a}).dropna(subset=["g"])
            rows.append(d[d.reg & (d.a > 0)])
    B = pd.concat(rows)
    B["eb"] = pd.cut(B.ecl, [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["book_by_entry_clv"] = B.groupby("eb", observed=True).g.agg(["size", "sum", "mean"])
    return out
