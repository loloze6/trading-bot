import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1,3,5,10)}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            for h in allr:
                idx = np.arange(0, n - h, h)
                allr[h] += list(c[idx + h] / c[idx] - 1)
            # market move: mean log return of coin + others
            lr = [np.log(df["close"] / df["close"].shift(1))]
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in df:
                    lr.append(np.log(df[col] / df[col].shift(1)))
            L = pd.concat(lr, axis=1)
            mkt = L.mean(axis=1, skipna=True)
            rel = L.iloc[:, 0] - mkt
            f = df["forecast"].fillna(0).values
            prev = np.r_[0, f[:-1]]
            cell = np.arange(n) // 3
            seen = set()
            for t in range(n):
                if f[t] > 0 and f[t] - prev[t] >= 2 and cell[t] not in seen:
                    seen.add(cell[t])
                    rec = dict(coin=coin, window=w, t=t, day=str(df["timestamp"].iloc[t])[:10],
                               year=str(df["timestamp"].iloc[t])[:4],
                               fc=f[t], mkt=mkt.iloc[t], rel=rel.iloc[t],
                               trend=df["regime_trend"].iloc[t], agit=df["regime_agitation"].iloc[t])
                    for h in (1, 3, 5, 10):
                        rec[f"r{h}"] = c[t + h] / c[t] - 1 if t + h < n else np.nan
                    rows.append(rec)
        for h in allr:
            drift[(coin, h)] = np.mean(allr[h]) if allr[h] else np.nan
            usual[(coin, h)] = np.std(allr[h]) if allr[h] else np.nan
    D = pd.DataFrame(rows)
    for h in (1, 3, 5, 10):
        D[f"x{h}"] = D[f"r{h}"] - D["coin"].map(lambda c: drift[(c, h)])

    def ct(s, days):
        m = s.notna()
        s = s[m]; d = days[m]
        n = len(s)
        if n < 3: return (np.nan, np.nan, n, 0)
        mu = s.mean()
        S = (s - mu).groupby(d).sum()
        G = len(S)
        if G < 2: return (mu, np.nan, n, G)
        var = G / (G - 1) * (S ** 2).sum() / n ** 2
        return (mu, mu / np.sqrt(var), n, G)

    def tab(g, col="x3"):
        out = {}
        for k, sub in D.groupby(g):
            mu, t, n, G = ct(sub[col], sub["day"])
            out[k] = dict(mean=mu, t=t, cases=n, days=G)
        return pd.DataFrame(out).T

    hz = pd.DataFrame({h: dict(zip(["mean", "t", "cases", "days"], ct(D[f"x{h}"], D["day"])))
                       for h in (1, 3, 5, 10)}).T
    D["mktq"] = pd.qcut(D["mkt"], 4, labels=["deepest", "q2", "q3", "shallowest"])
    D["relq"] = pd.qcut(D["rel"], 4, labels=["most_lag", "q2", "q3", "least_lag"])
    D["fcq"] = pd.qcut(D["fc"].rank(method="first"), 4, labels=["low", "q2", "q3", "high"])
    return {
        "horizons": hz,
        "by_trend": tab("trend"),
        "by_agit": tab("agit"),
        "by_trend_agit": tab(["trend", "agit"]),
        "by_mkt_fall": tab("mktq"),
        "by_lag": tab("relq"),
        "by_forecast": tab("fcq"),
        "by_coin": tab("coin"),
        "by_year": tab("year"),
        "by_window": tab("window"),
        "mkt_range": D["mkt"].describe(),
    }
