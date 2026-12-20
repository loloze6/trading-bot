def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    rk = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            cr = b["coin_rank"]
            r24 = cr.rolling(24, min_periods=24).mean() - 0.5
            sit = (r24 >= 0.3) | (r24 <= -0.3)
            rows.append({
                "coin": coin, "window": w, "bars": len(b),
                "rank_nonnull": cr.notna().mean(),
                "rank_min": cr.min(), "rank_med": cr.median(), "rank_max": cr.max(),
                "rank_nuniq": cr.nunique(),
                "mkt_nonnull": b["market_return"].notna().mean(),
                "sit_share": sit.mean(),
                "regime_trending": (b["regime"] == "trending").mean(),
                "fc_nonzero": (b["forecast"].fillna(0) != 0).mean(),
                "r24_q05": r24.quantile(0.05), "r24_q95": r24.quantile(0.95),
            })
            rk.append(cr.dropna())
    df = pd.DataFrame(rows)
    out["per coin"] = df.groupby("coin").agg(
        windows=("window", "count"), bars=("bars", "sum"),
        rank_nonnull=("rank_nonnull", "mean"), rank_min=("rank_min", "min"),
        rank_med=("rank_med", "median"), rank_max=("rank_max", "max"),
        rank_nuniq=("rank_nuniq", "max"), mkt_nonnull=("mkt_nonnull", "mean"),
        sit_share=("sit_share", "mean"), regime_trending=("regime_trending", "mean"),
        fc_nonzero=("fc_nonzero", "mean"), r24_q05=("r24_q05", "median"),
        r24_q95=("r24_q95", "median"))
    allr = pd.concat(rk)
    out["coin_rank quantiles"] = allr.quantile([0, .05, .1, .2, .5, .8, .9, .95, 1]).to_frame("rank")
    out["coin_rank top values"] = allr.round(3).value_counts().head(15).to_frame("n")
    # forecast nonzero in trending vs component recorded
    tot = {"trending bars": 0, "trending fc nonzero": 0, "fwd recorded": 0}
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            t = b["regime"] == "trending"
            tot["trending bars"] += int(t.sum())
            tot["trending fc nonzero"] += int((t & (b["forecast"].fillna(0) != 0)).sum())
            tot["fwd recorded"] += int(b["debug_info.components.fwd.last_history_value"].notna().sum())
    out["counts"] = pd.Series(tot)
    out["regime slots"] = pd.concat([b["regime"] for ws in data["bars"].values() for b in ws.values()]).value_counts().to_frame("n")
    return out
