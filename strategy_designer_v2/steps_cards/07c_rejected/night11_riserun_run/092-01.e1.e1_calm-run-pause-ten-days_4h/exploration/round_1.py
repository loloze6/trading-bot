def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in (6, 18, 60):
            g = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                g += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(g), np.std(g, ddof=1))
        for w, df in ws.items():
            c = df["close"].values
            reg = df["regime"].astype(str).values
            ts = pd.to_datetime(df["timestamp"])
            n = len(c)
            up = np.zeros(n, int)
            for i in range(1, n):
                up[i] = up[i-1] + 1 if c[i] > c[i-1] else 0
            for i in range(2, n):
                if c[i] < c[i-1] and up[i-1] >= 1:
                    k = up[i-1]
                    gk = c[i-1] / c[i-1-k] - 1 if i-1-k >= 0 else np.nan
                    rec = dict(coin=coin, w=w, i=i, run=min(k, 30), gain=gk,
                               inprof=reg[i] != "chop", day=str(ts.iloc[i].date()),
                               year=ts.iloc[i].year)
                    for h in (6, 18, 60):
                        rec["r%d" % h] = c[i+h] / c[i] - 1 if i + h < n else np.nan
                    rows.append(rec)
    ev = pd.DataFrame(rows)
    for h in (6, 18, 60):
        ev["u%d" % h] = ev["r%d" % h] - ev["coin"].map(lambda x: drift[(x, h)][0])
        ev["s%d" % h] = ev["u%d" % h] / ev["coin"].map(lambda x: drift[(x, h)][1])
    ev["rb"] = pd.cut(ev["run"], [0, 1, 2, 3, 5, 30], labels=["1", "2", "3", "4-5", "6+"])

    def summ(sub, h, name):
        sub = sub.dropna(subset=["u%d" % h]).copy()
        sub["cell"] = sub["i"] // h
        sub = sub.sort_values("i").groupby(["coin", "w", "cell"]).head(1)
        if len(sub) < 5:
            return None
        m = sub["u%d" % h].mean()
        dsum = sub.groupby("day")["u%d" % h].sum()
        dcnt = sub.groupby("day")["u%d" % h].count()
        se = np.sqrt(((dsum - dcnt * m) ** 2).sum()) / len(sub)
        return dict(group=name, h=h, cases=len(sub), days=sub["day"].nunique(),
                    unusual=round(m, 4), total=round(sub["r%d" % h].mean(), 4),
                    strength=round(sub["s%d" % h].mean(), 3), t=round(m / se, 2))

    out = []
    for h in (6, 18, 60):
        for prof in (True, False):
            base = ev[ev.inprof == prof]
            r = summ(base, h, f"prof={prof} all")
            if r: out.append(r)
            for rb in ["1", "2", "3", "4-5", "6+"]:
                r = summ(base[base.rb == rb], h, f"prof={prof} run {rb}")
                if r: out.append(r)
    res = {"by run and profile": pd.DataFrame(out)}
    out2 = []
    for h in (18, 60):
        for coin in ev.coin.unique():
            for prof in (True, False):
                r = summ(ev[(ev.coin == coin) & (ev.inprof == prof)], h, f"{coin} prof={prof}")
                if r: out2.append(r)
        for y in sorted(ev.year.unique()):
            r = summ(ev[(ev.year == y) & ev.inprof], h, f"{y} inprof")
            if r: out2.append(r)
    res["by coin and year"] = pd.DataFrame(out2)
    sub = ev.dropna(subset=["u60", "gain"])
    corr = {}
    for p in (True, False):
        s = sub[sub.inprof == p]
        for h in (18, 60):
            corr[f"prof={p} spearman run vs u{h}"] = round(s["run"].corr(s["u%d" % h], method="spearman"), 4)
            corr[f"prof={p} spearman gain vs u{h}"] = round(s["gain"].corr(s["u%d" % h], method="spearman"), 4)
        corr[f"prof={p} n events"] = len(s)
    res["rank corr (overlapping events)"] = pd.Series(corr)
    return res
