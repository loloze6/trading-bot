def explore(data):
    import pandas as pd, numpy as np
    H = 40
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for g in range(0, n, H):
                if g + H >= n:
                    continue
                rows.append({"coin": coin, "window": w,
                             "pos": g,
                             "day": pd.to_datetime(b["timestamp"].iloc[g]).normalize(),
                             "in_ra": bool(ra.iloc[g]),
                             "case": bool(b["forecast"].iloc[g] < 0),
                             "fc_neg_any_bar": float((b["forecast"] < 0).mean()),
                             "ret": b["close"].iloc[g + H] / b["close"].iloc[g] - 1})
    g = pd.DataFrame(rows)
    per_day = g.groupby("day").agg(coins=("coin", "count"), in_ra=("in_ra", "sum"), cases=("case", "sum"))
    summ = pd.Series({
        "grid_cells": len(g),
        "distinct_grid_days": per_day.shape[0],
        "grid_days_with_ra": int((per_day["in_ra"] > 0).sum()),
        "grid_days_with_case": int((per_day["cases"] > 0).sum()),
        "p_cell_in_ra": g["in_ra"].mean(),
        "p_case_given_ra": g.loc[g["in_ra"], "case"].mean(),
        "p_case_per_cell": g["case"].mean(),
        "mean_coins_per_grid_day": per_day["coins"].mean(),
        "grid_positions_per_window_max": g.groupby(["coin", "window"]).size().max(),
        "windows": g["window"].nunique(),
    })
    by_pos = g.groupby("pos").agg(cells=("case", "size"), in_ra=("in_ra", "sum"), cases=("case", "sum"))
    by_coins_on_day = per_day.groupby("coins").agg(days=("cases", "size"),
                                                   days_with_case=("cases", lambda s: int((s > 0).sum())))
    # outcome variation in regime cells (forecast<0 vs 0)
    ra_cells = g[g["in_ra"]]
    var = ra_cells.groupby("case")["ret"].agg(["count", "mean", "std"])
    return {"summary": summ, "by_grid_position": by_pos,
            "grid_days_by_coins_present": by_coins_on_day, "ret_in_regime_cells": var}
