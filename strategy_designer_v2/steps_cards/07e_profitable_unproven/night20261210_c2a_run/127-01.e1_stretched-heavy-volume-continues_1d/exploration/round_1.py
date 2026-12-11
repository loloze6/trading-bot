def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # ---- book decomposition on days of regime (rising) ----
    rows = []
    coin_mean_daily = {}
    for c in days:
        allr = pd.concat([d["coin_return"] for d in days[c].values()]).dropna()
        coin_mean_daily[c] = allr.mean()
    for c in days:
        for w, d in days[c].items():
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"])
            dd = dd.set_index("day")
            dd["trend"] = last["regime_trend"].reindex(dd.index)
            dd["agit"] = last["regime_agitation"].reindex(dd.index)
            dd["pos"] = last["postRebalance_current_allocation"].reindex(dd.index)
            dd["pos_prev"] = dd["pos"].shift(1); dd["trend_prev"] = dd["trend"].shift(1); dd["agit_prev"]=dd["agit"].shift(1)
            dd["coin"] = c; dd["win"] = w
            dd["year"] = dd.index.year
            rows.append(dd.reset_index())
    D = pd.concat(rows)
    R = D[D["trend_prev"] == "rising"].dropna(subset=["book_return", "coin_return"])
    R = R.assign(mkt=R["pos_prev"].fillna(0) * R["coin"].map(coin_mean_daily),
                 inpos=(R["pos_prev"].fillna(0).abs() > 1e-6))
    bk = R.groupby("day").agg(book=("book_return", "mean"), mkt=("mkt", "mean"), hold=("coin_return", "mean"))
    out["book_split_bps"] = pd.Series({"book_mean": bk.book.mean()*1e4, "market_part": bk.mkt.mean()*1e4,
                                       "timing": (bk.book-bk.mkt).mean()*1e4, "hold_mean": bk.hold.mean()*1e4,
                                       "days": len(bk), "share_inpos": R.inpos.mean()})
    g = R.groupby("coin").agg(n=("book_return", "size"), sum_book=("book_return", "sum"), inpos=("inpos", "mean"))
    out["book_by_coin"] = g
    out["book_by_year"] = R.groupby("year").agg(n=("book_return","size"), sum_book=("book_return","sum"), hold_sum=("coin_return","sum"))
    out["book_by_agit"] = R.groupby("agit_prev").agg(n=("book_return","size"), sum_book=("book_return","sum"), mean_inpos=("book_return", lambda x: np.nan))
    Rp = R[R.inpos]
    out["inpos_by_agit"] = Rp.groupby("agit_prev").agg(n=("book_return","size"), mean_bps=("book_return", lambda x: x.mean()*1e4), coin_bps=("coin_return", lambda x: x.mean()*1e4))
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c in data["trades"] for t in data["trades"][c].values() if len(t)])
    pl = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(pl), "sum": pl.sum(), "top10_sum": pl.head(10).sum(), "win_share": (pl > 0).mean(), "median": pl.median()})
    # ---- signal study, multiple horizons ----
    recs = {}
    for h in [1, 3, 5, 10]:
        cs = []
        for c in bars:
            allg = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(b) - h, h)
                allg.append(cl[idx + h] / cl[idx] - 1)
            mu = np.concatenate(allg).mean(); sd = np.concatenate(allg).std()
            for w, b in bars[c].items():
                b = b.reset_index(drop=True)
                cl = b["close"]; r = cl.pct_change()
                st = (cl / cl.rolling(20).mean() - 1) / r.rolling(20).std()
                vr = b["volume"] / b["volume"].shift(1).rolling(30).mean()
                fwd = cl.shift(-h) / cl - 1
                for i in range(0, len(b) - h, h):
                    if b.loc[i, "regime_trend"] != "rising" or pd.isna(st[i]) or pd.isna(vr[i]):
                        continue
                    cs.append((c, w, b.loc[i, "timestamp"], st[i], vr[i], b.loc[i, "regime_agitation"], fwd[i] - mu, (fwd[i]-mu)/sd))
        C = pd.DataFrame(cs, columns=["coin","win","ts","st","vr","agit","ex","str"])
        C["day"] = pd.to_datetime(C.ts).dt.floor("D")
        def ct(x):
            dsum = x.groupby("day")["ex"].apply(lambda s: (s - x.ex.mean()).sum())
            G = len(dsum); se = np.sqrt((dsum**2).sum() * G/(G-1)) / len(x)
            return x.ex.mean()/se if se > 0 else np.nan
        C["sbin"] = pd.cut(C.st, [-np.inf, 0, 1, 2, 3, np.inf])
        C["vbin"] = pd.cut(C.vr, [0, 1, 1.5, 2.5, np.inf])
        t1 = C.groupby("sbin", observed=True).apply(lambda x: pd.Series({"n": len(x), "ex_pct": x.ex.mean()*100, "t": ct(x)}))
        recs[f"h{h}_by_stretch"] = t1
        S = C[C.st >= 2]
        recs[f"h{h}_stretch2_by_vol"] = S.groupby("vbin", observed=True).apply(lambda x: pd.Series({"n": len(x), "ex_pct": x.ex.mean()*100, "t": ct(x)}))
        if h == 3:
            sig = S[S.vr >= 1]
            out["h3_signal_by_agit"] = sig.groupby("agit").apply(lambda x: pd.Series({"n": len(x), "ex_pct": x.ex.mean()*100, "t": ct(x)}))
            out["h3_signal_by_coin"] = sig.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "ex_pct": x.ex.mean()*100}))
            out["h3_rising_all_vs_signal"] = pd.Series({"all_rising_ex": C.ex.mean()*100, "t_all": ct(C), "n_all": len(C)})
            sig2 = C[C.st>=1]
            out["h3_st_ge1_corr"] = pd.Series({"corr_st_ex": stats.spearmanr(sig2.st, sig2.ex)[0], "corr_vr_ex": stats.spearmanr(sig2.vr, sig2.ex)[0], "n": len(sig2)})
    out.update(recs)
    return out
