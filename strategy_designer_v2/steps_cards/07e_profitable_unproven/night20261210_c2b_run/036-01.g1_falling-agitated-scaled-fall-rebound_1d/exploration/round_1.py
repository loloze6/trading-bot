def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    fwd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            pos = b["postRebalance_current_allocation"].astype(float).fillna(0)
            v = b["postRebalance_total_value"].astype(float)
            r1 = c.shift(-1) / c - 1
            book = v.shift(-1) / v - 1
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            dr = c / c.shift(1) - 1
            sd30 = dr.rolling(30).std()
            z = dr / sd30
            yr = pd.to_datetime(b["timestamp"]).dt.year
            df = pd.DataFrame({"coin": coin, "w": w, "yr": yr, "reg": reg, "pos": pos,
                               "r1": r1, "book": book, "z": z, "fc": b["forecast"].astype(float)})
            rows.append(df)
            for h in [1, 2, 3, 5, 10]:
                rh = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                g = pd.DataFrame({"coin": coin, "h": h, "z": z.iloc[idx].values,
                                  "reg": reg.iloc[idx].values, "rh": rh.iloc[idx].values})
                fwd.append(g)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["r1", "book"])
    F = pd.concat(fwd, ignore_index=True).dropna()
    # coin mean daily return over all windows
    cm = D.groupby("coin")["r1"].mean()
    D["cm"] = D["coin"].map(cm)
    R = D[D.reg]
    out["by_coin"] = R.groupby("coin").agg(n=("book", "size"), book_mean_bps=("book", lambda x: x.mean()*1e4),
                                          book_sum=("book", "sum"), coin_mean_bps=("r1", lambda x: x.mean()*1e4),
                                          avgpos=("pos", "mean"), coin_alltime_bps=("cm", lambda x: x.mean()*1e4))
    out["by_window"] = R.groupby("w").agg(n=("book", "size"), book_sum=("book", "sum"), coin_sum=("r1", "sum"), avgpos=("pos", "mean"))
    out["by_year"] = R.groupby("yr").agg(n=("book", "size"), book_sum=("book", "sum"), coin_mean_bps=("r1", lambda x: x.mean()*1e4))
    gross = R["pos"] * R["r1"]
    mkt = R["pos"] * R["cm"]
    out["decomp_bps"] = pd.Series({"book_net": R["book"].mean()*1e4, "gross": gross.mean()*1e4,
                                   "market_rise": mkt.mean()*1e4, "timing": (gross - mkt).mean()*1e4,
                                   "hold_coin_in_regime": R["r1"].mean()*1e4, "share_in_pos": (R.pos.abs() > 0).mean()})
    # gross by forecast state: days just after a signal vs held on
    R2 = R.copy()
    R2["sig"] = R2["fc"] > 0
    out["gross_by_signal_today"] = R2.groupby("sig").apply(lambda g: pd.Series({"n": len(g), "gross_bps": (g.pos*g.r1).mean()*1e4,
                        "coin_bps": g.r1.mean()*1e4, "t_coin": stats.ttest_1samp(g.r1, 0).statistic}))
    # forward returns by horizon and z bucket, in regime vs out
    F["zb"] = pd.cut(F["z"], [-99, -2, -1, -0.3, 0.3, 1, 99])
    F["ex"] = F["rh"] - F.groupby(["coin", "h"])["rh"].transform("mean")
    Fr = F[F.reg]
    out["fwd_reg_ex_bps"] = Fr.groupby(["h", "zb"])["ex"].agg(lambda x: x.mean()*1e4).unstack()
    out["fwd_reg_n"] = Fr.groupby(["h", "zb"])["ex"].size().unstack()
    out["fwd_reg_t"] = Fr.groupby(["h", "zb"])["ex"].agg(lambda x: stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan).unstack()
    out["fwd_notreg_ex_bps"] = F[~F.reg].groupby(["h", "zb"])["ex"].agg(lambda x: x.mean()*1e4).unstack()
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    p = T["net_profit_loss_percent"].astype(float).sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top10_sum": p.head(10).sum(), "win_share": (p > 0).mean(),
                               "mean": p.mean(), "median": p.median(), "mean_days": T["duration_minutes"].astype(float).mean()/1440})
    return out
