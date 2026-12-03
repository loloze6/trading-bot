def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            b["r0"] = r
            b["nxt"] = c.shift(-1) / c - 1
            b["sd90"] = r.rolling(90, min_periods=30).std()
            b["z"] = r / b["sd90"]
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cloc"] = (b["close"] - b["low"]) / rng
            b["r3"] = c / c.shift(3) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            b["prev_r"] = r.shift(1)
            b["alloc"] = b["postRebalance_current_allocation"]
            b["chg"] = (b["alloc"] - b["previous_allocation"]).abs()
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos"] = np.arange(len(b))
            rows.append(b[["coin","win","year","pos","r0","nxt","z","cloc","r3","r10","r20","prev_r","forecast","alloc","chg","inreg","sd90"]])
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["nxt"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(drift)
    reg = d[d["inreg"] & d["nxt"].notna()]
    sig = reg[reg["forecast"] > 0].copy()
    nosig = reg[reg["forecast"] <= 0]
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "mean_nxt": g["nxt"].mean(), "mean_ex": g["ex"].mean(),
                          "t_ex": g["ex"].mean() / (g["ex"].std() / np.sqrt(max(len(g),1))) if len(g) > 2 else np.nan,
                          "mean_alloc": g["alloc"].mean()})
    out["sig_vs_nosig"] = pd.DataFrame({"signal": summ(sig), "no_signal_in_regime": summ(nosig),
                                        "all_bars_out_regime": summ(d[~d["inreg"] & d["nxt"].notna()])})
    sig["fq"] = pd.qcut(sig["forecast"].rank(method="first"), 5, labels=False)
    out["by_forecast_quintile"] = sig.groupby("fq").apply(summ).join(sig.groupby("fq")["forecast"].mean().rename("fc"))
    sig["zq"] = pd.qcut(sig["z"].rank(method="first"), 5, labels=False)
    out["by_z_quintile"] = sig.groupby("zq").apply(summ).join(sig.groupby("zq")["z"].mean().rename("z"))
    sig["clq"] = pd.cut(sig["cloc"], [-0.01, 0.2, 0.4, 0.6, 1.01])
    out["by_close_loc"] = sig.groupby("clq").apply(summ)
    for k in ["r10", "r20", "prev_r"]:
        sig[k+"q"] = pd.qcut(sig[k].rank(method="first"), 4, labels=False)
        out["by_"+k] = sig.groupby(k+"q").apply(summ).join(sig.groupby(k+"q")[k].mean().rename(k))
    out["by_year"] = sig.groupby("year").apply(summ)
    out["by_coin"] = sig.groupby("coin").apply(summ)
    # condition alone checks: no-signal regime bars by r10 quartile
    ns = nosig.copy()
    ns["r10q"] = pd.qcut(ns["r10"].rank(method="first"), 4, labels=False)
    out["nosig_by_r10"] = ns.groupby("r10q").apply(summ).join(ns.groupby("r10q")["r10"].mean().rename("r10"))
    # book on regime days: book return next day
    bd = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            b = data["bars"][coin][w]
            dd = dd.copy().reset_index(drop=True)
            inreg = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            if len(inreg) != len(dd): continue
            dd["inreg"] = inreg
            dd["bnext"] = dd["book_return"].shift(-1)
            dd["cnext"] = dd["coin_return"].shift(-1)
            dd["alloc"] = b["postRebalance_current_allocation"].values
            dd["r10"] = (b["close"] / b["close"].shift(10) - 1).values
            dd["coin"] = coin; dd["win"] = w; dd["pos"] = np.arange(len(dd))
            bd.append(dd[dd["inreg"] & dd["bnext"].notna()])
    bd = pd.concat(bd, ignore_index=True)
    bd["wn"] = bd["win"].str[1:].astype(int)
    daily = bd.groupby(["wn", "day"]).agg(b=("bnext", "mean"), c=("cnext", "mean")).reset_index().sort_values(["wn", "day"])
    out["book_vs_hold"] = pd.DataFrame({"book": [daily.b.mean(), daily.b.std(), daily.b.mean()/daily.b.std()*np.sqrt(365)],
                                        "hold": [daily.c.mean(), daily.c.std(), daily.c.mean()/daily.c.std()*np.sqrt(365)]},
                                       index=["mean", "sd", "sharpe"])
    v = (1 + daily["b"]).cumprod().values
    peak = np.maximum.accumulate(v); dd_ = v / peak - 1
    i = dd_.argmin(); j = v[:i+1].argmax()
    daily["seg"] = 0; daily.iloc[j:i+1, daily.columns.get_loc("seg")] = 1
    out["deepest_fall"] = pd.Series({"depth": dd_.min(), "days": i - j, "window_at_peak": daily["wn"].iloc[j], "window_at_trough": daily["wn"].iloc[i],
                                     "book_mean_in_fall": daily["b"].iloc[j:i+1].mean(), "hold_mean_in_fall": daily["c"].iloc[j:i+1].mean()})
    out["book_by_window"] = daily.groupby("wn").agg(n=("b", "size"), book=("b", "mean"), hold=("c", "mean"))
    # book contribution by r10 of held coin-days
    held = bd[bd["alloc"] > 0].copy()
    held["r10q"] = pd.qcut(held["r10"].rank(method="first"), 4, labels=False)
    out["held_by_r10"] = held.groupby("r10q").agg(n=("bnext", "size"), book=("bnext", "mean"), coin=("cnext", "mean"), r10=("r10", "mean"))
    out["trades_cost"] = pd.Series({"mean_chg_on_sig": sig["chg"].mean(), "mean_alloc_on_sig": sig["alloc"].mean(),
                                    "share_regime_bars_signal": len(sig) / len(reg)})
    return out
