def explore(data):
    import numpy as np, pandas as pd
    H = [1, 3, 5, 10, 20]
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allret = {h: [] for h in H}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; v = df["volume"].values.astype(float); lo = df["low"].values
            n = len(df)
            for h in H:
                idx = np.arange(0, n - h, h)
                allret[h].extend(list(c[idx + h] / c[idx] - 1))
            m20 = pd.Series(v).shift(1).rolling(20).mean().values
            ratio = v / m20
            rt = df["regime_trend"].values; ra = df["regime_agitation"].values
            ts = pd.to_datetime(df["timestamp"])
            for t in range(21, n):
                k = None
                for kk in range(1, 5):
                    if t - kk >= 0 and np.isfinite(ratio[t - kk]) and ratio[t - kk] >= 2:
                        k = kk; break
                if k is None:
                    continue
                cd = t - k
                held = np.min(c[cd + 1:t + 1]) >= lo[cd]
                norm_days = [j for j in range(cd + 1, t + 1) if np.isfinite(ratio[j]) and ratio[j] <= 1]
                normalised = len(norm_days) > 0
                speed = (np.log(ratio[cd]) - np.log(ratio[norm_days[0]])) / (norm_days[0] - cd) if normalised else np.nan
                cret = c[cd] / c[cd - 1] - 1 if cd >= 1 else np.nan
                rng = df["high"].values[cd] - lo[cd]
                cloc = (c[cd] - lo[cd]) / rng if rng > 0 else np.nan
                r = dict(coin=coin, win=w, pos=t, day=ts[t].normalize(), year=ts[t].year,
                         reg=f"{rt[t]} {ra[t]}", k=k, held=held, normalised=normalised, speed=speed,
                         cratio=ratio[cd], cret=cret, cloc=cloc,
                         ret5past=c[t] / c[t - 5] - 1 if t >= 5 else np.nan)
                for h in H:
                    r[f"f{h}"] = c[t + h] / c[t] - 1 if t + h < n else np.nan
                rows.append(r)
        drift[coin] = {h: np.mean(allret[h]) for h in H}
    ev = pd.DataFrame(rows)
    for h in H:
        ev[f"u{h}"] = ev[f"f{h}"] - ev["coin"].map(lambda x: drift[x][h])

    def tclust(sub, col):
        s = sub.dropna(subset=[col])
        nn = len(s)
        if nn < 3: return (nn, np.nan, np.nan)
        m = s[col].mean()
        S = (s[col] - m).groupby(s["day"]).sum()
        D = len(S)
        if D < 2: return (nn, m, np.nan)
        se = np.sqrt(D / (D - 1) * (S ** 2).sum()) / nn
        return (nn, m, m / se)

    def dedupe(sub, h):
        s = sub.copy(); s["cell"] = s["pos"] // h
        return s.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)

    def table(sub, groupcol=None):
        out = []
        for h in H:
            d = dedupe(sub, h)
            if groupcol is None:
                n_, m, t = tclust(d, f"u{h}"); out.append(dict(h=h, n=n_, mean_unusual=m, t=t, mean_total=d[f"f{h}"].mean()))
            else:
                for g, gs in d.groupby(groupcol):
                    n_, m, t = tclust(gs, f"u{h}"); out.append(dict(h=h, g=g, n=n_, mean_unusual=m, t=t))
        return pd.DataFrame(out)

    fa = ev[ev.reg == "falling agitated"]
    base = fa[fa.held & fa.normalised]
    res = {}
    res["FA situation (held, normalised) by h"] = table(base)
    res["FA held vs broken"] = table(fa, "held")
    res["FA normalised or not (held)"] = table(fa[fa.held], "normalised")
    b2 = base.copy(); b2["speedq"] = pd.qcut(b2["speed"], 3, labels=["slow", "mid", "fast"])
    res["FA speed terciles"] = table(b2, "speedq")
    b3 = fa[fa.held].copy(); b3["climax_day"] = np.where(b3["cret"] < 0, "down", "up")
    res["FA climax day down/up (held)"] = table(b3, "climax_day")
    b4 = fa[fa.held].copy(); b4["cratio_q"] = pd.qcut(b4["cratio"], 3, labels=["low", "mid", "high"])
    res["FA climax ratio terciles (held)"] = table(b4, "cratio_q")
    oth = ev[ev.held & ev.normalised].copy()
    res["situation by regime h5/h10"] = table(oth, "reg").query("h in [5,10]")
    d5 = dedupe(fa[fa.held], 5)
    res["FA held by coin h5"] = d5.groupby("coin")["u5"].agg(["count", "mean"])
    res["FA held by year h5"] = d5.groupby("year")["u5"].agg(["count", "mean"])
    b5 = fa[fa.held].copy(); b5["past5"] = pd.qcut(b5["ret5past"], 3, labels=["fell", "mid", "rose"])
    res["FA past 5d return terciles (held)"] = table(b5, "past5")
    # baseline: every FA grid bar
    allfa = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True); c = df["close"].values; n = len(df)
            for p in range(0, n - 5, 5):
                if df["regime_trend"].iat[p] == "falling" and df["regime_agitation"].iat[p] == "agitated":
                    allfa.append(c[p + 5] / c[p] - 1 - drift[coin][5])
    res["FA all grid bars h5 unusual"] = pd.Series({"n": len(allfa), "mean": np.mean(allfa), "t": np.mean(allfa) / (np.std(allfa, ddof=1) / np.sqrt(len(allfa)))})
    return res
