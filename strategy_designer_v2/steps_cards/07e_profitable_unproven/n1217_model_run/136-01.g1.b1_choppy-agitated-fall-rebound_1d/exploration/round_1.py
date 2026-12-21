def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    ev = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            pos = b["postRebalance_current_allocation"].fillna(0)
            rnext = c.shift(-1) / c - 1
            bk = b["postRebalance_total_value"]
            bnext = bk.shift(-1) / bk - 1
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            df = pd.DataFrame({"coin": coin, "w": w, "year": yr, "ts": b["timestamp"], "pos": pos,
                               "rn": rnext, "bn": bnext, "reg": reg, "mkt": pos * mu,
                               "gain": pos * rnext, "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(df)
            # event study on every bar
            r = c.pct_change()
            s20 = r.rolling(20).std()
            z = (-r / s20).where(r < 0)
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (c - b["low"]) / rng
            for h in [1, 2, 3, 5, 10]:
                fr = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                e = pd.DataFrame({"coin": coin, "w": w, "h": h, "z": z.iloc[idx].values, "fr": fr.iloc[idx].values,
                                  "trend": b["regime_trend"].iloc[idx].values, "agit": b["regime_agitation"].iloc[idx].values,
                                  "cl": cl.iloc[idx].values, "ts": b["timestamp"].iloc[idx].values})
                ev.append(e)
    R = pd.concat(rows)
    RR = R[R["reg"] & R["bn"].notna()]
    day = RR.groupby("ts").agg(bn=("bn", "mean"), hold=("rn", "mean"), mkt=("mkt", "mean"), gain=("gain", "mean"),
                               n=("coin", "size"), w=("w", "first"), year=("year", "first"))
    sh = lambda x: x.mean() / x.std() * np.sqrt(365)
    out["book_days"] = pd.Series({"days": len(day), "mean_bn_bps": day.bn.mean() * 1e4, "t": day.bn.mean() / day.bn.std() * np.sqrt(len(day)),
                                  "sharpe": sh(day.bn), "hold_sharpe": sh(day.hold), "mkt_part_bps": day.mkt.mean() * 1e4,
                                  "gain_bps": day.gain.mean() * 1e4, "hold_mean_bps": day.hold.mean() * 1e4})
    s = day.bn.sort_values(ascending=False)
    out["concentration"] = pd.Series({"top5_share_of_sum": s.head(5).sum() / s.sum(), "top10": s.head(10).sum() / s.sum(),
                                      "top20": s.head(20).sum() / s.sum(), "sum_bn": s.sum(), "median_bps": s.median() * 1e4})
    out["by_window"] = day.groupby("w").agg(days=("bn", "size"), sum_bn=("bn", "sum"), mean_bps=("bn", lambda x: x.mean() * 1e4),
                                            hold_sum=("hold", "sum"))
    out["by_year"] = day.groupby("year").agg(days=("bn", "size"), sum_bn=("bn", "sum"), hold_sum=("hold", "sum"))
    out["by_coin"] = RR.groupby("coin").agg(coindays=("bn", "size"), sum_gain=("gain", "sum"), sum_hold=("rn", "sum"),
                                           mean_pos=("pos", "mean"))
    E = pd.concat(ev)
    E = E[E["fr"].notna()]
    drift = E.groupby(["coin", "h"])["fr"].transform("mean")
    E["un"] = E["fr"] - drift
    E["reg6"] = E["trend"] + " " + E["agit"]
    F = E[E["z"].notna()].copy()
    F["zq"] = pd.cut(F["z"], [0, 0.5, 1, 1.5, 2, 99])
    def tt(x):
        return pd.Series({"n": len(x), "mean_un_pct": x.mean() * 100, "t": x.mean() / x.std() * np.sqrt(len(x)) if len(x) > 2 else np.nan})
    out["falls_by_regime_h"] = F.groupby(["reg6", "h"])["un"].apply(tt).unstack()
    CA = F[F.reg6 == "choppy agitated"]
    out["CA_by_zq_h"] = CA.groupby(["h", "zq"], observed=True)["un"].apply(tt).unstack()
    out["CA_by_closeloc_h2"] = CA[CA.h == 2].groupby(pd.cut(CA[CA.h == 2]["cl"], [-0.01, 0.33, 0.66, 1.01]), observed=True)["un"].apply(tt).unstack()
    # up days too in CA (non-fall)
    U = E[E["z"].isna() & (E.reg6 == "choppy agitated")]
    out["CA_nonfall_by_h"] = U.groupby("h")["un"].apply(tt).unstack()
    out["CA_all_by_h"] = E[E.reg6 == "choppy agitated"].groupby("h")["un"].apply(tt).unstack()
    return out
