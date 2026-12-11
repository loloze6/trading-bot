def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    fc_rows = []
    comp_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            rows.append({"coin": coin, "win": w, "bars": len(b), "fallcalm": int(fc.sum()),
                         "det_unknown": int((b["regime"] == "unknown").sum()),
                         "det_unknown_in_fc": int(((b["regime"] == "unknown") & fc).sum()),
                         "fc_nonzero": int(((b["forecast"] != 0) & fc).sum()),
                         "any_nonzero": int((b["forecast"] != 0).sum()),
                         "fc_neg": int(((b["forecast"] < 0) & fc).sum()),
                         "alloc_nonzero": int((b["postRebalance_current_allocation"].abs() > 1e-9).sum())})
            for v, g in b.groupby(["regime"]):
                fc_rows.append({"regime": v if not isinstance(v, tuple) else v[0], "n": len(g)})
            comp_rows.append({"coin": coin, "dbg_comp_nonnull": int(b["debug_info.components"].notna().sum()),
                              "sample": str(b.loc[fc, "debug_info.components"].dropna().head(1).tolist())[:300]})
    df = pd.DataFrame(rows)
    out["per coin"] = df.groupby("coin")[["bars", "fallcalm", "det_unknown", "det_unknown_in_fc", "fc_nonzero", "fc_neg", "any_nonzero", "alloc_nonzero"]].sum()
    out["per window"] = df.groupby("win")[["bars", "fallcalm", "det_unknown_in_fc", "fc_nonzero"]].sum()
    out["detector regime counts"] = pd.DataFrame(fc_rows).groupby("regime")["n"].sum()
    out["components debug"] = pd.DataFrame(comp_rows).groupby("coin").first()
    # trend/agitation crosstab
    allb = pd.concat([b[["regime_trend", "regime_agitation", "regime"]] for wins in data["bars"].values() for b in wins.values()])
    out["trend x agitation"] = pd.crosstab(allb["regime_trend"], allb["regime_agitation"])
    out["trend x detector"] = pd.crosstab(allb["regime_trend"] + "_" + allb["regime_agitation"], allb["regime"])
    return out
