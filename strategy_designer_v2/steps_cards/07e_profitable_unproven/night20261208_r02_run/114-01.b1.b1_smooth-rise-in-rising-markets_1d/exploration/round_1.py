def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # ---- book on regime days, per coin-day ----
    rows = []
    coin_mean_daily = {}
    for c in bars:
        allr = []
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = b.groupby("day").last()
            r = d["close"].pct_change()
            allr.append(r.dropna())
            pos = d["postRebalance_current_allocation"].shift(1)
            reg = d["regime_trend"].shift(1)
            agi = d["regime_agitation"].shift(1)
            bv = d["postRebalance_total_value"]
            br = bv.pct_change()
            df = pd.DataFrame({"coin": c, "w": w, "year": d.index.year, "r": r, "pos": pos,
                               "reg": reg, "agi": agi, "br": br, "dayidx": d.index})
            rows.append(df.dropna(subset=["r", "pos", "reg", "br"]))
        coin_mean_daily[c] = pd.concat(allr).mean()
    cd = pd.concat(rows)
    cd = cd[cd.reg == "rising"]
    cd["mkt"] = cd["pos"] * cd["coin"].map(coin_mean_daily)
    daily = cd.groupby("dayidx").agg(br=("br", "mean"), mkt=("mkt", "mean"), hold=("r", "mean"))
    out["book_decomp_bps"] = pd.Series({"book_mean": daily.br.mean()*1e4, "from_market_rise": daily.mkt.mean()*1e4,
                                         "timing": (daily.br.mean()-daily.mkt.mean())*1e4,
                                         "hold_mean": daily.hold.mean()*1e4, "n_days": len(daily),
                                         "mean_pos": cd.pos.mean()})
    # per coin contribution: sum of coin br / ncoins that day
    nday = cd.groupby("dayidx")["coin"].transform("count")
    cd["contrib"] = cd["br"] / nday
    tot = cd["contrib"].sum()
    out["by_coin"] = cd.groupby("coin").agg(share_of_gain=("contrib", lambda x: x.sum()/tot),
                                            coin_days=("br", "size"), mean_br_bps=("br", lambda x: x.mean()*1e4),
                                            mean_hold_bps=("r", lambda x: x.mean()*1e4), mean_pos=("pos", "mean"))
    out["by_window"] = cd.groupby("w").agg(share=("contrib", lambda x: x.sum()/tot), n=("br", "size"),
                                           br_bps=("br", lambda x: x.mean()*1e4), hold_bps=("r", lambda x: x.mean()*1e4))
    out["by_agitation"] = cd.groupby("agi").agg(share=("contrib", lambda x: x.sum()/tot), n=("br", "size"),
                                                br_bps=("br", lambda x: x.mean()*1e4), hold_bps=("r", lambda x: x.mean()*1e4),
                                                pos=("pos", "mean"))
    # top days concentration
    s = daily.br.sort_values(ascending=False)
    out["top_days"] = pd.Series({"top10_share": s.head(10).sum()/s.sum(), "top30_share": s.head(30).sum()/s.sum(),
                                 "excl_top10_mean_bps": s.iloc[10:].mean()*1e4})
    # ---- grid analysis: forward returns at several horizons, by ER and return separately ----
    g = []
    for c in bars:
        for w, b in bars[c].items():
            cl = b["close"].values; n = len(cl)
            reg = b["regime_trend"].values; agi = b["regime_agitation"].values
            lr = np.log(cl)
            for t in range(0, n, 14):
                if t < 28 or t + 14 >= n: continue
                ret28 = cl[t]/cl[t-28]-1
                er = abs(lr[t]-lr[t-28]) / np.abs(np.diff(lr[t-28:t+1])).sum()
                rec = {"coin": c, "w": w, "t": t, "day": b["timestamp"].iloc[t], "reg": reg[t], "agi": agi[t],
                       "ret28": ret28, "er": er, "fc": b["forecast"].iloc[t]}
                for h in (3, 7, 14):
                    rec[f"f{h}"] = cl[t+h]/cl[t]-1 if t+h < n else np.nan
                g.append(rec)
    g = pd.DataFrame(g)
    g = g[g.reg == "rising"]
    g["f14x"] = g["f14"] - g["coin"].map({c: v*14 for c, v in coin_mean_daily.items()})
    def tstat(x):
        x = x.dropna(); return x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan
    up = g[g.ret28 > 0]; dn = g[g.ret28 <= 0]
    out["grid_up_vs_down"] = pd.DataFrame({"n": [len(up), len(dn)], "f14x_mean": [up.f14x.mean(), dn.f14x.mean()],
                                           "t": [tstat(up.f14x), tstat(dn.f14x)]}, index=["ret28>0", "ret28<=0"])
    up = up.copy()
    up["er_q"] = pd.qcut(up.er, 3, labels=["lowER", "midER", "highER"])
    up["ret_q"] = pd.qcut(up.ret28, 3, labels=["smallR", "midR", "bigR"])
    out["up_by_ret_x_er_f14x"] = up.pivot_table(index="ret_q", columns="er_q", values="f14x", aggfunc="mean", observed=False)
    out["up_by_ret_x_er_n"] = up.pivot_table(index="ret_q", columns="er_q", values="f14x", aggfunc="count", observed=False)
    out["up_by_agi"] = up.groupby("agi").agg(n=("f14x", "size"), f14x=("f14x", "mean"), t=("f14x", tstat))
    out["corr_rank"] = pd.Series({"ret28_vs_f14x": stats.spearmanr(up.ret28, up.f14x, nan_policy="omit")[0],
                                  "er_vs_f14x": stats.spearmanr(up.er, up.f14x, nan_policy="omit")[0],
                                  "ret28_vs_f3": stats.spearmanr(up.ret28, up.f3, nan_policy="omit")[0],
                                  "ret28_vs_f7": stats.spearmanr(up.ret28, up.f7, nan_policy="omit")[0]})
    # all rising grid: mean f14x unconditional
    out["rising_all_f14x"] = pd.Series({"n": len(g), "mean": g.f14x.mean(), "t": tstat(g.f14x)})
    return out
