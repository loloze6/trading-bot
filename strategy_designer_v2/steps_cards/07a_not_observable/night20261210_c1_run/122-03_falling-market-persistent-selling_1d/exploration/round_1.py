def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            f = b["regime_trend"] == "falling"
            lh = b.get("debug_info.components.down_share.last_history_value")
            pp = b.get("debug_info.components.down_share.post_pipeline_value")
            rows.append({
                "coin": coin, "w": w, "bars": len(b), "falling": int(f.sum()),
                "slot_unknown_on_falling": int((b.loc[f, "regime"] == "unknown").sum()),
                "slot_chop_on_falling": int((b.loc[f, "regime"] == "chop").sum()),
                "lh_notna_falling": int(lh[f].notna().sum()) if lh is not None else -1,
                "pp_notna_falling": int(pp[f].notna().sum()) if pp is not None else -1,
                "lh_mean_falling": float(pd.to_numeric(lh[f], errors="coerce").mean()) if lh is not None else np.nan,
                "lh_min_falling": float(pd.to_numeric(lh[f], errors="coerce").min()) if lh is not None else np.nan,
                "pp_min_falling": float(pd.to_numeric(pp[f], errors="coerce").min()) if pp is not None else np.nan,
                "pp_max_falling": float(pd.to_numeric(pp[f], errors="coerce").max()) if pp is not None else np.nan,
                "fc_nonzero_all": int((b["forecast"] != 0).sum()),
                "fc_nonzero_falling": int((b.loc[f, "forecast"] != 0).sum()),
            })
    df = pd.DataFrame(rows)
    agg = df.groupby("coin")[["bars","falling","slot_unknown_on_falling","slot_chop_on_falling","lh_notna_falling","pp_notna_falling","fc_nonzero_all","fc_nonzero_falling"]].sum()
    allb = pd.concat([b for ws in data["bars"].values() for b in ws.values()])
    f = allb["regime_trend"] == "falling"
    ct = pd.crosstab(allb["regime_trend"], allb["regime"])
    lh = pd.to_numeric(allb.get("debug_info.components.down_share.last_history_value"), errors="coerce")
    pp = pd.to_numeric(allb.get("debug_info.components.down_share.post_pipeline_value"), errors="coerce")
    desc = pd.DataFrame({"lh_falling": lh[f].describe(), "pp_falling": pp[f].describe(), "lh_all": lh.describe(), "pp_all": pp.describe()})
    # recompute share of up closes over 20 days on falling grid bars
    rec = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            c = b["close"].values
            up = pd.Series(np.r_[np.nan, (np.diff(c) > 0).astype(float)])
            share = up.rolling(20).mean() - 0.5
            g = b.iloc[::10]
            idx = g.index[g["regime_trend"] == "falling"]
            for i in idx:
                pos = b.index.get_loc(i)
                if pos + 10 < len(b):
                    rec.append({"share": share.iloc[pos], "fwd": c[pos+10]/c[pos]-1, "coin": coin})
    r = pd.DataFrame(rec).dropna()
    recs = {"n_grid_falling": len(r), "share_lt0": float((r.share < 0).mean()), "share_mean": float(r.share.mean()),
            "corr_share_fwd": float(r[["share","fwd"]].corr().iloc[0,1])}
    return {"per_coin": agg, "trend_by_slot": ct, "component_desc": desc, "recomputed": pd.Series(recs)}
