def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = data["days"][coin][w].copy()
            d["day"] = pd.to_datetime(d["day"]).dt.floor("D")
            m = d.merge(b[["day","regime_trend","regime_agitation","forecast","postRebalance_current_allocation","close","volume"]].rename(columns={"close":"c2"}), on="day", how="left")
            m = m.sort_values("day").reset_index(drop=True)
            m["book_next"] = m["book_return"].shift(-1)
            m["coin_next"] = m["coin_return"].shift(-1)
            m["ret1"] = m["close"].pct_change()
            m["ret5"] = m["close"]/m["close"].shift(5)-1
            m["ret20"] = m["close"]/m["close"].shift(20)-1
            sd = m["ret1"].rolling(20).std()
            m["z1"] = m["ret1"]/sd
            m["volr"] = m["volume"]/m["volume"].rolling(20).mean()
            m["sd20"] = sd
            m["coin"] = coin; m["win"] = w; m["wn"] = int(w[1:])
            rows.append(m)
    A = pd.concat(rows, ignore_index=True)
    A = A[A["book_next"].notna()]
    R = A[A["regime_trend"]=="choppy"].copy()
    R["held"] = R["postRebalance_current_allocation"].abs()>1e-9
    book = R.groupby(["wn","day"]).agg(br=("book_next","mean"), hr=("coin_next","mean"), n=("coin","size")).reset_index().sort_values(["wn","day"])
    v = (1+book["br"]).cumprod(); dd = v/v.cummax()-1
    book["dd"]=dd.values
    # deepest fall: locate
    i_t = dd.idxmin(); trough_pos = book.index.get_loc(i_t)
    peak_pos = int(np.argmax(v.values[:trough_pos+1]))
    fall = book.iloc[peak_pos:trough_pos+1]
    out = {}
    out["maxdd"] = float(dd.min())
    out["deepest fall: days, windows"] = f"{len(fall)} days, windows {sorted(fall.wn.unique())}"
    # by window
    out["by window"] = book.groupby("wn").agg(days=("br","size"), mean_bps=("br",lambda x: x.mean()*1e4), sum=("br","sum"), hold_sum=("hr","sum"), mindd=("dd","min")).round(4)
    # held coin-days by agitation
    H = R[R["held"]]
    def agg(g):
        return pd.Series({"n":len(g),"book_bps":g.book_next.mean()*1e4,"t":stats.ttest_1samp(g.book_next,0).statistic,"coin_next_bps":g.coin_next.mean()*1e4,"sd_bps":g.book_next.std()*1e4})
    out["held by agitation"] = H.groupby("regime_agitation").apply(agg).round(2)
    # condition alone: coin next ret in choppy by agitation, signal vs no signal
    R["sig"] = R["forecast"]>0
    out["coin next by agit x sig"] = R.groupby(["regime_agitation","sig"]).coin_next.agg(["size","mean","std"]).assign(mean=lambda x: x["mean"]*1e4)
    # prior 20-day trend in held days
    H = H.copy()
    H["r20q"] = pd.qcut(H["ret20"], 4, labels=False, duplicates="drop")
    out["held by ret20 quartile"] = H.groupby("r20q").apply(agg).round(2)
    H["r5q"] = pd.qcut(H["ret5"], 4, labels=False, duplicates="drop")
    out["held by ret5 quartile"] = H.groupby("r5q").apply(agg).round(2)
    H["sdq"] = pd.qcut(H["sd20"], 4, labels=False, duplicates="drop")
    out["held by sd20 quartile"] = H.groupby("sdq").apply(agg).round(2)
    # fall period: what held
    F = R[(R.wn.isin(fall.wn.unique())) & (R.day>=fall.day.min()) & (R.day<=fall.day.max()) & R.held]
    out["fall coin-days: coin, agit"] = F.groupby(["coin","regime_agitation"]).agg(n=("book_next","size"), sum=("book_next","sum"), r20=("ret20","mean"), r5=("ret5","mean")).round(4)
    out["fall: held mean ret20, ret5, z1, volr"] = F[["ret20","ret5","z1","volr"]].mean().round(3)
    out["all held mean ret20, ret5, z1, volr"] = H[["ret20","ret5","z1","volr"]].mean().round(3)
    # 10 worst book days
    out["worst book days profile"] = book.nsmallest(15,"br")[["wn","br","hr","n"]].round(4)
    return out
