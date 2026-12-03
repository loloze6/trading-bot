import numpy as np, pandas as pd

def explore(data):
    H = 40
    bars = data["bars"]
    recs = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            fc = df["forecast"].fillna(0)
            for i in range(0, n, H):
                full = i + H < n
                recs.append({"coin": coin, "window": w, "pos": i, "full": full,
                             "day": str(pd.to_datetime(df["timestamp"].iloc[i]).date()),
                             "ra": bool(ra.iloc[i]), "case": bool(fc.iloc[i] < 0) and full})
    g = pd.DataFrame(recs)
    gf = g[g["full"]]
    per_window = gf.groupby("window").agg(coins=("coin", "nunique"),
                                         grid_days=("day", "nunique"),
                                         coin_cells=("day", "size"),
                                         ra_cells=("ra", "sum"),
                                         cases=("case", "sum"))
    per_day = gf.groupby("day").agg(coins=("coin", "size"), ra=("ra", "sum"), cases=("case", "sum"))
    # rate a grid day carries a case, by how many coins ran that day
    by_ncoins = per_day.groupby("coins").agg(days=("cases", "size"),
                                            days_with_case=("cases", lambda x: (x > 0).sum()),
                                            mean_cases=("cases", "mean"))
    # same-day RA across coins: when one coin is RA on a grid day, share of others RA
    shared = per_day[per_day["ra"] > 0]
    out = {
        "per window (full grid cells)": per_window,
        "distinct grid days (full)": gf["day"].nunique(),
        "grid days with any RA coin": int((per_day["ra"] > 0).sum()),
        "grid days with any case": int((per_day["cases"] > 0).sum()),
        "grid days by coins running": by_ncoins,
        "on RA grid days, mean share of running coins in RA": (shared["ra"] / shared["coins"]).mean(),
        "share of coin cells RA": gf["ra"].mean(),
        "share of RA coin cells that are cases": gf.loc[gf["ra"], "case"].mean(),
        "position of full grid cells per window": gf.groupby("pos").size(),
    }
    return out
