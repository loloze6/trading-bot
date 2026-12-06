def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    case_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            ret1 = b["close"].pct_change()
            down = ret1 < 0
            fpos = b["forecast"] > 0
            grid = np.zeros(n, bool); grid[::10] = True
            fwd = b["close"].shift(-10) / b["close"] - 1
            yr = pd.to_datetime(b["timestamp"]).dt.year.iloc[0]
            rows.append(dict(coin=coin, window=w, year=yr, bars=n,
                             regime_bars=int(reg.sum()),
                             regime_down=int((reg & down).sum()),
                             fpos=int(fpos.sum()),
                             cases_grid=int((fpos & grid & fwd.notna()).sum()),
                             grid_regime=int((reg & grid).sum())))
            for i in np.where(fpos.values)[0]:
                case_rows.append(dict(coin=coin, window=w, f=b["forecast"].iloc[i],
                                      fwd=fwd.iloc[i], ongrid=bool(grid[i])))
    df = pd.DataFrame(rows)
    out["per coin"] = df.groupby("coin")[["bars","regime_bars","regime_down","fpos","cases_grid","grid_regime"]].sum()
    out["per window"] = df.groupby("window")[["bars","regime_bars","regime_down","fpos","cases_grid"]].sum()
    out["per year"] = df.groupby("year")[["bars","regime_bars","regime_down","fpos","cases_grid"]].sum()
    c = pd.DataFrame(case_rows)
    out["forecast spread (all f>0 bars)"] = c["f"].describe()
    out["fwd10 all f>0 bars"] = c["fwd"].describe()
    out["share regime bars"] = float(df.regime_bars.sum()/df.bars.sum())
    # f>0 bars per regime period length
    return out
