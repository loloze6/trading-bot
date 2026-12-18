def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    reg = {}
    sit_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            r = b["bitfinex_usd_lending"]
            f = b["forecast"]
            rows.append({"coin": coin, "window": w, "bars": len(b),
                         "rate_nonnull": int(r.notna().sum()),
                         "rate_nonzero": int((r.fillna(0) != 0).sum()),
                         "rate_nunique": int(r.nunique()),
                         "fc_nonzero": int((f.fillna(0) != 0).sum()),
                         "fc_nan": int(f.isna().sum())})
            for k, v in b["regime"].astype(str).value_counts().items():
                reg[k] = reg.get(k, 0) + int(v)
            # rebuild situation
            ra = r.abs()
            m = ra.shift(1).rolling(90, min_periods=22).mean()
            z = r * 10 / m
            ret3 = b["close"] / b["close"].shift(3) - 1
            sit = (z >= 10) & (ret3 < 0)
            sit_rows.append({"coin": coin, "window": w,
                             "z_valid": int(z.notna().sum()),
                             "z_ge10": int((z >= 10).sum()),
                             "fall3": int((ret3 < 0).sum()),
                             "situation": int(sit.sum())})
    df = pd.DataFrame(rows)
    out["coverage_by_coin"] = df.groupby("coin")[["bars", "rate_nonnull", "rate_nonzero", "rate_nunique", "fc_nonzero", "fc_nan"]].sum()
    out["coverage_by_window"] = df.groupby("window")[["bars", "rate_nonnull", "rate_nonzero", "fc_nonzero"]].sum()
    out["regime_counts"] = pd.Series(reg)
    s = pd.DataFrame(sit_rows)
    out["situation_by_coin"] = s.groupby("coin")[["z_valid", "z_ge10", "fall3", "situation"]].sum()
    allr = pd.concat([b["bitfinex_usd_lending"] for wins in data["bars"].values() for b in wins.values()])
    out["rate_describe"] = allr.describe()
    # debug components sample
    b0 = data["bars"]["BTCUSD"][sorted(data["bars"]["BTCUSD"].keys())[-1]]
    out["debug_regime_values"] = b0["debug_info.regime"].astype(str).value_counts().head(10)
    out["debug_components_example"] = str(b0["debug_info.components"].dropna().astype(str).head(1).tolist())[:600]
    return out
