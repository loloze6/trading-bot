def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for c in bars:
        # coin mean daily return over all windows
        allr = pd.concat([days[c][w]["coin_return"] for w in days[c]]).dropna()
        mu = allr.mean()
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["alloc"] = b["postRebalance_current_allocation"].fillna(0)
            b["contrib"] = b["alloc"] * b["ret1"]
            b["mkt"] = b["alloc"] * mu
            b["coin"] = c; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["box"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["day_ret"] = b["close"] / b["close"].shift(1) - 1
            b["mad20"] = b["day_ret"].abs().rolling(20).mean()
            b["scaled"] = b["day_ret"] / b["mad20"]
            for h in [1, 3, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    B = B.dropna(subset=["ret1"])
    # decomposition per coin
    g = B.groupby("coin").agg(n=("contrib", "size"), contrib_bps=("contrib", lambda x: x.mean()*1e4),
                              mkt_bps=("mkt", lambda x: x.mean()*1e4), share_in=("alloc", lambda x: (x != 0).mean()),
                              sum_contrib=("contrib", "sum"))
    g["timing_bps"] = g["contrib_bps"] - g["mkt_bps"]
    out["by_coin"] = g.round(3)
    tot = pd.Series({"contrib_bps": B["contrib"].mean()*1e4, "mkt_bps": B["mkt"].mean()*1e4,
                     "timing_bps": (B["contrib"] - B["mkt"]).mean()*1e4,
                     "t_contrib": stats.ttest_1samp(B.groupby("timestamp")["contrib"].mean(), 0).statistic,
                     "t_timing": stats.ttest_1samp(B.assign(x=B["contrib"]-B["mkt"]).groupby("timestamp")["x"].mean(), 0).statistic})
    out["total"] = tot.round(3)
    out["by_window"] = B.groupby("win").agg(contrib_bps=("contrib", lambda x: x.mean()*1e4),
                                            timing_bps=("contrib", lambda x: 0), sum_contrib=("contrib", "sum"),
                                            n=("contrib", "size")).drop(columns="timing_bps").round(3)
    out["by_box"] = B.groupby("box").agg(n=("contrib", "size"), in_share=("alloc", lambda x: (x != 0).mean()),
                                         sum_contrib=("contrib", "sum"),
                                         contrib_in_bps=("contrib", lambda x: x[x != 0].mean()*1e4)).round(4)
    out["by_regime_slot"] = B.groupby("regime").agg(n=("contrib", "size"), sum_contrib=("contrib", "sum"),
                                                    in_share=("alloc", lambda x: (x != 0).mean())).round(4)
    # horizon test: up days in regime (r20>0), non overlapping grid h, slope of fwd return on scaled, and also all days
    res = []
    for h in [1, 3, 5, 10, 20]:
        allf = B[B["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        for cond_name, cond in [("up_r20pos", (B["r20"] > 0) & (B["day_ret"] > 0)),
                                ("up_r20neg", (B["r20"] <= 0) & (B["day_ret"] > 0)),
                                ("down_r20pos", (B["r20"] > 0) & (B["day_ret"] < 0))]:
            S = B[cond & (B["pos"] % h == 0)].dropna(subset=[f"f{h}", "scaled"])
            y = S[f"f{h}"] - S["coin"].map(allf)
            x = S["scaled"].clip(-5, 5)
            if len(S) > 30:
                sl = stats.linregress(x, y)
                dm = y.groupby(S["timestamp"]).sum()
                res.append({"h": h, "cond": cond_name, "n": len(S), "slope": sl.slope, "t_slope": sl.slope/sl.stderr,
                            "mean_excess_pct": y.mean()*100, "t_mean_by_day": dm.mean()/(dm.std(ddof=1)/np.sqrt(len(dm)))*1})
    out["horizon"] = pd.DataFrame(res).round(4)
    # top trades share
    T = pd.concat([data["trades"][c][w].assign(coin=c) for c in data["trades"] for w in data["trades"][c]], ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    k = max(1, int(len(p)*0.05))
    out["trades"] = pd.Series({"n": len(p), "sum_net": p.sum(), "top5pct_sum": p.head(k).sum(),
                               "win_rate": (p > 0).mean(), "median": p.median()}).round(3)
    out["by_year"] = B.groupby("year").agg(sum_contrib=("contrib", "sum"), contrib_bps=("contrib", lambda x: x.mean()*1e4)).round(3)
    return out
