import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 40
    bars = data["bars"]
    rows = []
    case_rows = []
    allgrid = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            fc = df["forecast"].fillna(0)
            yr = pd.to_datetime(df["timestamp"]).dt.year
            rows.append({"coin": coin, "window": w, "bars": n,
                         "year": int(yr.iloc[0]),
                         "ra_bars": int(ra.sum()),
                         "fc_neg_bars": int((fc < 0).sum()),
                         "ra_and_neg": int((ra & (fc < 0)).sum()),
                         "grid_full": len([i for i in range(0, n, H) if i + H < n])})
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                r = df["close"].iloc[i + H] / df["close"].iloc[i] - 1
                allgrid.append({"coin": coin, "r": r})
                case_rows.append({"coin": coin, "window": w, "year": int(yr.iloc[i]),
                                  "ra": bool(ra.iloc[i]), "fc": fc.iloc[i], "r": r,
                                  "day": str(pd.to_datetime(df["timestamp"].iloc[i]).date())})
    t = pd.DataFrame(rows)
    c = pd.DataFrame(case_rows)
    g = pd.DataFrame(allgrid)
    drift = g.groupby("coin")["r"].mean()
    sd = g.groupby("coin")["r"].std()
    c["ex_short"] = -(c["r"] - c["coin"].map(drift))
    cases = c[c["fc"] < 0]
    ra_grid = c[c["ra"]]
    per_coin = t.groupby("coin")[["bars", "ra_bars", "fc_neg_bars", "ra_and_neg", "grid_full"]].sum()
    per_coin["windows"] = t.groupby("coin").size()
    per_coin["grid_cases_fc_neg"] = cases.groupby("coin").size()
    per_coin["grid_ra"] = ra_grid.groupby("coin").size()
    per_coin["drift40"] = drift
    per_coin["sd40"] = sd
    per_year = c.groupby("year").agg(grid=("r", "size"), grid_ra=("ra", "sum"),
                                     cases=("fc", lambda x: (x < 0).sum()))
    bars_per_window = t.groupby("window")["bars"].median()
    fcneg = pd.concat([df["forecast"] for wins in bars.values() for df in wins.values()])
    fdesc = fcneg[fcneg < 0].describe()
    share_neg_in_ra = None
    out = {
        "per coin": per_coin,
        "per year (grid)": per_year,
        "bars per window (median)": bars_per_window,
        "negative forecast distribution": fdesc,
        "cases total": len(cases),
        "case distinct days": cases["day"].nunique(),
        "case mean ex_short": cases["ex_short"].mean(),
        "case sd ex_short": cases["ex_short"].std(),
        "case t simple": stats.ttest_1samp(cases["ex_short"], 0).statistic if len(cases) > 2 else np.nan,
        "ra grid bars": len(ra_grid),
        "share of ra grid bars with fc<0": (ra_grid["fc"] < 0).mean(),
        "ra bars share of all bars": t["ra_bars"].sum() / t["bars"].sum(),
    }
    return out
