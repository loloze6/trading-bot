def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.copy()
            ts = pd.to_datetime(b["timestamp"])
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            raw = b.get("debug_info.components.recovery_speed.last_history_value")
            raw = raw if raw is not None else pd.Series(np.nan, index=b.index)
            sit = reg & (raw.fillna(0) > 0)
            fc = b["forecast"].fillna(0)
            # cases: forecast rise >= 2 from previous bar, one per 5-bar grid cell
            rise = (fc - fc.shift(1).fillna(0)) >= 2
            cell = np.arange(len(b)) // 5
            case = pd.Series(rise.values, index=cell).groupby(level=0).any()
            # sharp falls (any regime), recomputed: 1-day return < -2 * prior 20d std
            r = b["close"].pct_change()
            sd = r.rolling(20).std().shift(1)
            fall = r < -2 * sd
            rows.append(dict(coin=coin, window=w, year=int(ts.iloc[0].year), bars=len(b),
                             regime_bars=int(reg.sum()), raw_recorded=int(raw.notna().sum()),
                             sit_bars=int(sit.sum()), sharp_falls_all=int(fall.sum()),
                             sharp_falls_regime=int((fall & reg).sum()),
                             fc_pos=int((fc > 0).sum()), cases=int(case.sum())))
    df = pd.DataFrame(rows)
    per_coin = df.groupby("coin")[["bars","regime_bars","raw_recorded","sit_bars","sharp_falls_all","sharp_falls_regime","fc_pos","cases"]].sum()
    per_year = df.groupby("year")[["bars","regime_bars","sit_bars","sharp_falls_all","sharp_falls_regime","cases"]].sum()
    per_win = df.groupby("window")[["bars","regime_bars","sit_bars","sharp_falls_regime","cases"]].sum()
    # trend/agitation shares
    allb = pd.concat([b[["regime_trend","regime_agitation"]] for wins in bars.values() for b in wins.values()])
    share = (allb["regime_trend"] + " " + allb["regime_agitation"]).value_counts(normalize=True)
    # forecast spread on positive bars
    fcs = pd.concat([b["forecast"] for wins in bars.values() for b in wins.values()])
    return {"per_coin": per_coin, "per_year": per_year, "per_window": per_win,
            "regime_share": share, "forecast_pos_describe": fcs[fcs > 0].describe(),
            "regime_bars_total": int(df.regime_bars.sum())}
