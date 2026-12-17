def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = pd.Series(b["close"].values)
            n = len(b)
            r4 = c.pct_change(4)
            r8 = c.pct_change(8)
            scale = r4.abs().rolling(720, min_periods=200).mean()
            f24 = c.shift(-24) / c - 1
            f48 = c.shift(-48) / c - 1
            closeh = (ts.dt.hour + 1) % 24
            idx3 = np.where(closeh == 3)[0]
            for i in idx3:
                if i + 48 >= n or i < 8 or np.isnan(scale.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, day=ts.iloc[i].floor("D"),
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 z3=r4.iloc[i] / scale.iloc[i], z1=r4.iloc[i-2] / scale.iloc[i],
                                 z8=r8.iloc[i] / (2 * scale.iloc[i]),
                                 f24=f24.iloc[i], f48=f48.iloc[i],
                                 f24_from1=c.iloc[i+22] / c.iloc[i-2] - 1 if i + 22 < n else np.nan))
    d = pd.DataFrame(rows)
    d = d[d.trend == "choppy"].copy()
    for col in ["f24", "f48", "f24_from1"]:
        d[col + "x"] = d[col] - d.groupby("coin")[col].transform("mean")
    def summ(g, z, f):
        s = -np.sign(g[z]) * g[f]
        dd = s.groupby(g["day"]).sum()
        t = s.mean() / (dd.std(ddof=1) * np.sqrt(len(dd)) / len(g)) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(dd), mean=s.mean(), t=t))
    out = {}
    tab = {}
    for z in ["z1", "z3", "z8"]:
        for f in ["f24x", "f48x", "f24_from1x"]:
            tab[f"{z}|{f}"] = summ(d, z, f)
    out["signal variant x horizon (choppy, unusual)"] = pd.DataFrame(tab).T
    d["big"] = d["z3"].abs() > d["z3"].abs().median()
    tab = {}
    for a in ["agitated", "calm", "unknown"]:
        for bg in [True, False]:
            g = d[(d.agit == a) & (d.big == bg)]
            tab[f"{a} big={bg} 24"] = summ(g, "z3", "f24x")
            tab[f"{a} big={bg} 48"] = summ(g, "z3", "f48x")
    out["agitation x size"] = pd.DataFrame(tab).T
    # condition alone: plain drift of coin over 24h by agitation in choppy (no signal sign), and unsigned abs move
    out["condition alone: raw 24h mean / |24h| by agit"] = d.groupby("agit").agg(
        mean24=("f24", "mean"), abs24=("f24", lambda x: x.abs().mean()), n=("f24", "size"))
    # graded inside agitated: slope by tercile
    ag = d[d.agit != "calm"].copy()
    ag["q"] = pd.qcut(ag["z3"].abs(), 3, labels=False)
    out["not-calm by |z3| tercile, 24 and 48"] = pd.concat(
        [ag.groupby("q").apply(lambda g: summ(g, "z3", "f24x")).add_suffix("_24"),
         ag.groupby("q").apply(lambda g: summ(g, "z3", "f48x")).add_suffix("_48")], axis=1)
    # book daily returns by agitation and drawdown
    dr = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            b = data["bars"][coin][w]
            ts = pd.to_datetime(b["timestamp"], utc=True)
            last = b.assign(day=ts.dt.floor("D")).groupby("day")[["regime_trend", "regime_agitation"]].last()
            x = dd.copy(); x["day"] = pd.to_datetime(x["day"], utc=True)
            x = x.merge(last.shift(1).reset_index(), on="day", how="left")
            x["coin"] = coin; x["w"] = w
            dr.append(x)
    dr = pd.concat(dr)
    dr = dr[dr.regime_trend == "choppy"]
    out["book day return by agitation (choppy days)"] = dr.groupby("regime_agitation").agg(
        mean_book=("book_return", "mean"), sd_book=("book_return", "std"),
        mean_coin=("coin_return", "mean"), n=("book_return", "size"))
    tr = pd.concat([t for wins in data["trades"].values() for t in wins.values()])
    tr["eh"] = (pd.to_datetime(tr["entry_time"], utc=True).dt.hour) % 24
    out["trades by entry hour"] = tr.groupby("eh").agg(n=("net_profit_loss_percent", "size"),
        pnl=("profit_loss_percent", "mean"), net=("net_profit_loss_percent", "mean"),
        dur=("duration_minutes", lambda x: x.mean() / 60)).query("n>20")
    return out
