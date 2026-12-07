def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    yr_rows = []
    fc_vals = []
    excess = []
    for coin, wins in data["bars"].items():
        # coin mean 10-bar return over grid in all windows
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - 10, 10):
                allret.append(c[i+10]/c[i]-1)
        mu = np.mean(allret) if allret else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            fpos = b["forecast"] > 0
            grid = b.index % 10 == 0
            c = b["close"].values
            n_grid_case = 0
            for i in b.index[grid & fpos]:
                if i + 10 < len(b):
                    n_grid_case += 1
                    excess.append(c[i+10]/c[i]-1-mu)
            yr = pd.to_datetime(b["timestamp"]).dt.year.mode().iloc[0]
            rows.append(dict(coin=coin, window=w, year=yr, bars=len(b), rising_calm=int(rc.sum()),
                             fpos=int(fpos.sum()), rc_ret10pos=int((rc & (b["close"]>b["close"].shift(10))).sum()),
                             grid_cases=n_grid_case))
            fc_vals.extend(b.loc[fpos, "forecast"].tolist())
    df = pd.DataFrame(rows)
    out["per_coin"] = df.groupby("coin")[["bars","rising_calm","rc_ret10pos","fpos","grid_cases"]].sum()
    out["per_window"] = df.groupby("window")[["bars","rising_calm","fpos","grid_cases"]].sum()
    out["per_year"] = df.groupby("year")[["bars","rising_calm","fpos","grid_cases"]].sum()
    out["share_rc_of_bars"] = df.rising_calm.sum()/df.bars.sum()
    out["share_fpos_of_rc"] = df.fpos.sum()/max(df.rising_calm.sum(),1)
    out["total_grid_cases_explore"] = int(df.grid_cases.sum())
    fc = pd.Series(fc_vals)
    out["forecast_dist"] = fc.describe()
    ex = pd.Series(excess)
    out["excess_dist"] = ex.describe()
    # rising calm share among all regime-known bars per coin
    return out
