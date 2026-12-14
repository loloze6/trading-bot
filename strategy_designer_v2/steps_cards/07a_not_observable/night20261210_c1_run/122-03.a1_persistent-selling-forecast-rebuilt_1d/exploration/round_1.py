def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            d = {}
            d["coin"] = coin; d["window"] = w
            d["bars"] = len(b)
            d["falling"] = int((b["regime_trend"] == "falling").sum())
            d["unknown_trend"] = int((b["regime_trend"] == "unknown").sum())
            d["slot_unknown"] = int((b["regime"] == "unknown").sum())
            d["slot_chop"] = int((b["regime"] == "chop").sum())
            d["fc_nonzero"] = int((b["forecast"].fillna(0) != 0).sum())
            col = "debug_info.components.down_share.last_history_value"
            d["comp_recorded"] = int(b[col].notna().sum()) if col in b else -1
            d["alloc_nonzero"] = int((b["postRebalance_current_allocation"].fillna(0).abs() > 1e-9).sum())
            rows.append(d)
    df = pd.DataFrame(rows)
    g = df.groupby("coin")[["bars","falling","unknown_trend","slot_unknown","slot_chop","fc_nonzero","comp_recorded","alloc_nonzero"]].sum()
    out["per_coin"] = g
    out["totals"] = df[["bars","falling","unknown_trend","slot_unknown","slot_chop","fc_nonzero","comp_recorded","alloc_nonzero"]].sum()
    # cross tab regime slot vs regime_trend
    allb = pd.concat([b[["regime","regime_trend","debug_info.regime","debug_info.bars_in_regime"]].assign(coin=c) for c, ws in data["bars"].items() for b in ws.values()])
    out["slot_x_trend"] = pd.crosstab(allb["regime"], allb["regime_trend"])
    out["debug_regime_x_trend"] = pd.crosstab(allb["debug_info.regime"].astype(str), allb["regime_trend"])
    # down share among falling bars, recomputed from closes
    vals = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            up = (b["close"].diff() > 0).astype(float)
            share_up = up.rolling(20).mean()
            m = b["regime_trend"] == "falling"
            vals.append(pd.DataFrame({"down_share": 1 - share_up[m], "w": w}))
    v = pd.concat(vals).dropna()
    out["down_share_falling_describe"] = v["down_share"].describe()
    out["share_falling_down_majority"] = float((v["down_share"] > 0.5).mean())
    # falling bars per window
    out["falling_per_window"] = df.groupby("window")[["bars","falling"]].sum()
    return out
