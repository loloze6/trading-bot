def explore(data):
    import numpy as np, pandas as pd
    rows = []
    sit_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            low30 = b["low"].shift(1).rolling(30, min_periods=30).min()
            # index of prior 30-bar low and its volume ratio
            vol = b["volume"]
            vmean20 = vol.shift(1).rolling(20, min_periods=20).mean()
            vratio = vol / vmean20
            idx = np.full(n, -1)
            lows = b["low"].values
            for t in range(31, n):
                seg = lows[t-30:t]
                idx[t] = t-30 + int(np.argmin(seg))
            lowvr = np.array([vratio.iloc[i] if i >= 0 else np.nan for i in idx])
            dist = (b["close"] / low30 - 1) * 100
            near = dist.between(-2, 2)
            heavy = pd.Series(lowvr, index=b.index) >= 1.5
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            chop = b["regime_trend"] == "choppy"
            agit = b["regime_agitation"] == "agitated"
            light = vol < vmean20
            sit = near & heavy
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for y in yr.unique():
                m = yr == y
                rows.append(dict(coin=coin, window=w, year=int(y), bars=int(m.sum()),
                                 regime_bars=int((reg & m).sum()),
                                 chop=int((chop&m).sum()), agit=int((agit&m).sum()),
                                 near=int((near & m).sum()), sit=int((sit & m).sum()),
                                 sit_light=int((sit & light & m).sum()),
                                 sit_reg=int((sit & reg & m).sum()),
                                 sit_reg_light=int((sit & reg & light & m).sum()),
                                 active=int(((b["forecast"] > 0) & m).sum())))
            # forward 5-day returns on grid for situation bars, all regimes
            c = b["close"].values
            for t in range(0, n - 5, 5):
                # any situation bar in the cell
                cell = range(t, min(t + 5, n - 5))
                for s in cell:
                    if bool(sit.iloc[s]) and bool(light.iloc[s]):
                        sit_rows.append(dict(coin=coin, inreg=bool(reg.iloc[s]),
                                             trend=b["regime_trend"].iloc[s], agit=b["regime_agitation"].iloc[s],
                                             r5=c[s+5]/c[s]-1, lv=-np.log(vratio.iloc[s])))
                        break
    df = pd.DataFrame(rows)
    by_coin = df.groupby("coin")[["bars","regime_bars","chop","agit","near","sit","sit_light","sit_reg","sit_reg_light","active"]].sum()
    by_year = df.groupby("year")[["bars","regime_bars","near","sit","sit_light","sit_reg","sit_reg_light","active"]].sum()
    s = pd.DataFrame(sit_rows)
    out = {"by_coin": by_coin, "by_year": by_year}
    if len(s):
        g = s.groupby(["trend","agit"])["r5"].agg(["count","mean","std"])
        out["light_retest_cases_by_regime_r5"] = g
        out["light_retest_cells_total"] = len(s)
    out["coins_present"] = ", ".join(sorted(data["bars"].keys()))
    return out
