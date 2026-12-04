def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            b = b.sort_values("ts").reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["fwd2"] = b["close"].shift(-2) / b["close"] - 1
            b["past5"] = b["close"] / b["close"].shift(5) - 1
            b["past20"] = b["close"] / b["close"].shift(20) - 1
            rng = (b["high"] - b["low"])
            b["rng_rel"] = rng / rng.rolling(20).mean()
            b["clpos"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["dayret"] = b["close"] / b["close"].shift(1) - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"]
            b["bookret"] = b["postRebalance_total_value"].shift(-1)  # placeholder
            v = b["postRebalance_total_value"]
            b["book_r"] = v.shift(-1) / v - 1  # approx next-day book move
            b["coin"] = coin; b["window"] = w
            b["year"] = b["ts"].dt.year
            b["grid"] = (np.arange(len(b)) % 2 == 0)
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    reg = df[df["inreg"]].copy()
    # book on regime days: day return = from prev day close; use position at prev close * coin return
    reg["contrib"] = reg["pos"] * reg["ret1"]
    daily = reg.groupby("day")["contrib"].mean().dropna()
    hold = reg.groupby("day")["ret1"].mean().dropna()
    eq = (1 + daily).cumprod()
    dd = eq / eq.cummax() - 1
    out["book_regime_days"] = pd.Series({"n_days": len(daily), "mean_bps": daily.mean()*1e4, "sd_bps": daily.std()*1e4,
                                         "sharpe": daily.mean()/daily.std()*np.sqrt(365), "maxdd": dd.min(),
                                         "hold_mean_bps": hold.mean()*1e4})
    # deepest drawdown episodes: locate trough and peak
    trough = dd.idxmin()
    peak = eq[:trough].idxmax()
    ep = reg[(reg["day"] >= peak) & (reg["day"] <= trough)]
    out["dd_episode"] = ep.groupby(["coin", "window"]).agg(days=("contrib", "size"), sum_contrib=("contrib", "sum"),
                         mean_pos=("pos", "mean"), coin_ret_sum=("ret1", "sum"), mean_past20=("past20", "mean")).reset_index()
    # by window and coin contribution
    out["by_window"] = reg.groupby("window").agg(days=("contrib", "size"), sum_contrib=("contrib", "sum"),
                                                 coin_sum=("ret1", "sum"), mean_pos=("pos", "mean"))
    out["by_coin"] = reg.groupby("coin").agg(days=("contrib", "size"), sum_contrib=("contrib", "sum"),
                                             coin_sum=("ret1", "sum"), mean_pos=("pos", "mean"))
    # signal cases: forecast>0 on grid, fwd2
    mean2 = df[df["grid"]]["fwd2"].groupby(df["coin"]).mean()
    reg["ex2"] = reg["fwd2"] - reg["coin"].map(mean2)
    cases = reg[(reg["forecast"] > 0) & reg["grid"]].dropna(subset=["ex2"])
    noc = reg[(reg["forecast"] <= 0) & reg["grid"]].dropna(subset=["ex2"])
    def tst(x):
        return pd.Series({"n": len(x), "mean%": x.mean()*100, "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out["cases_vs_none"] = pd.DataFrame({"cases": tst(cases["fwd2"]), "no_signal": tst(noc["fwd2"])})
    cases["fq"] = pd.qcut(cases["forecast"], 4, labels=False, duplicates="drop")
    out["by_forecast_q"] = cases.groupby("fq")["fwd2"].apply(tst).unstack()
    # past 20 conditions
    for nm, col in [("past20", "past20"), ("past5", "past5"), ("dayret", "dayret")]:
        allg = reg[reg["grid"]].dropna(subset=[col, "fwd2"]).copy()
        allg["q"] = pd.qcut(allg[col], 3, labels=["low", "mid", "high"])
        allg["sig"] = allg["forecast"] > 0
        out["fwd2_by_"+nm] = allg.groupby(["q", "sig"])["fwd2"].apply(tst).unstack()
    # daily contributions distribution: worst days
    out["worst_days_share"] = pd.Series({"sum_all": daily.sum(), "sum_worst10": daily.nsmallest(10).sum(),
                                         "sum_best10": daily.nlargest(10).sum()})
    # holding length of positions vs pos>0 days with forecast 0
    out["pos_when_fc0"] = pd.Series({"days_pos>0": (reg["pos"] > 0).sum(),
                                     "days_pos>0_fc0": ((reg["pos"] > 0) & (reg["forecast"] <= 0)).sum(),
                                     "contrib_fc0": reg.loc[(reg["pos"] > 0) & (reg["forecast"] <= 0), "contrib"].sum(),
                                     "contrib_fcpos": reg.loc[(reg["forecast"] > 0), "contrib"].sum()})
    return out
