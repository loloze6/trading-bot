import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    feats_all = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["r1"] = c.pct_change()
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            rng = (b["high"] - b["low"]) / c
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["rng_rel"] = rng / rng.rolling(20).mean()
            b["vol_rel"] = b["volume"] / b["volume"].rolling(20).mean()
            b["dist_low20"] = c / b["low"].rolling(20).min() - 1
            b["dist_high20"] = c / b["high"].rolling(20).max() - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["age"] = b.get("debug_info.components.stretch_age.last_history_value")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            for h in (3, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            feats_all.append(b)
    A = pd.concat(feats_all, ignore_index=True)
    res = []
    for h in (3, 10):
        g = A[A["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        usual = g.groupby("coin")[f"f{h}"].std()
        G = g[g["fa"]].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        G = G.dropna(subset=["ex"])
        out[f"h{h} fa cases, mean ex, t"] = f"{len(G)}, {G['ex'].mean():.4f}, {stats.ttest_1samp(G['ex'],0).statistic:.2f}"
        for f in ["r1","r5","r20","clv","rng_rel","vol_rel","dist_low20","dist_high20","vol20","age"]:
            d = G.dropna(subset=[f])
            if len(d) < 20: continue
            q = d[f].rank(pct=True)
            top = d.loc[q > 2/3, "ex"]; bot = d.loc[q <= 1/3, "ex"]
            dm = d.groupby("day").agg(x=(f,"mean"), y=("ex","mean"))
            sl = stats.linregress(dm["x"], dm["y"])
            res.append({"h": h, "feat": f, "n": len(d), "days": len(dm),
                        "top_minus_bot": top.mean()-bot.mean(),
                        "welch_t": stats.ttest_ind(top, bot, equal_var=False).statistic,
                        "slope_t_daypooled": sl.slope/sl.stderr if sl.stderr>0 else np.nan})
        if h == 3:
            out["h3 by weekday"] = G.groupby("wd")["ex"].agg(["count","mean"])
        out[f"h{h} by coin"] = G.groupby("coin")["ex"].agg(["count","mean"])
    out["feature scan"] = pd.DataFrame(res)
    # book on fa days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w].copy()
            bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last = bb.groupby("day")[["regime_trend","regime_agitation","postRebalance_current_allocation"]].last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.merge(last, left_on="day", right_index=True, how="left")
            dd["fa_prev"] = ((dd["regime_trend"]=="falling")&(dd["regime_agitation"]=="agitated")).shift(1)
            dd["coin"]=coin; dd["win"]=w
            D.append(dd)
    D = pd.concat(D)
    F = D[D["fa_prev"]==True]
    out["fa days: book vs coin daily mean"] = f"{len(F)}, book {F['book_return'].mean():.5f}, coin {F['coin_return'].mean():.5f}"
    out["fa coin-days by window"] = F.groupby("win")["coin_return"].agg(["count","mean"])
    return out
