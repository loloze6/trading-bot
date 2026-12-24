"""After the one reading: the figures the study session asked for that final.py does not print, from the trades it kept (read_once.py). No order is simulated again, nothing is chosen.
  STUDY_CACHE=DIR VENV_PYTHON limits/final_figures.py      -> final_figures.json
For each of the three readings (fills a tick beyond): right of 100, gain a fill, fills a day, by year; t by separate fall; the share of fills that come 10 coins or more within the hour; worst hour, day and fall valued every minute, at size 1; the most money at work.
Why this can't leak: finished trades, revalued."""
import json
import numpy as np, pandas as pd, sim, book, fast, final
def value(name, load, first):
    T = pd.read_pickle(sim.CACHE.parent / f"final_trades_{name.replace(' ', '_')}.pkl"); k = T[(T.em >= 0) & (T.day >= first)]; I, V, W, live, when = [], [], [], [], []
    for c in sorted(T.coin.unique()):
        a = load(c, "final"); live.append(pd.Series(1, index=pd.date_range(pd.to_datetime(a["t0"] * 60, unit="s") + pd.Timedelta(days=-(-(a["first"] + 90 * 1440) // 1440)), pd.to_datetime((a["t0"] + len(a["c"]) - 1) * 60, unit="s").normalize())))
        for q in k[k.coin == c].itertuples():
            v = np.diff(np.concatenate([[q.ep], a["c"][q.em:q.xm], [q.xp]])) / q.ep * q.size; v[0] -= q.size * (sim.MAKER if q.ek else sim.MARKET); v[-1] -= q.size * (sim.MAKER if q.xk else sim.MARKET) * q.xp / q.ep; I.append(np.arange(q.em, q.xm + 1) + a["t0"]); V.append(v); W.append(np.full(len(v), q.size)); when.append((q.Index, q.em + a["t0"]))
    n = pd.concat(live).groupby(level=0).sum(); x = pd.DataFrame({"v": np.concatenate(V), "w": np.concatenate(W)}, index=np.concatenate(I)).groupby(level=0).sum(); t = pd.to_datetime(x.index * 60, unit="s"); x = x.div(n.reindex(t.normalize()).to_numpy(), axis=0).set_axis(t); assert not x.v.isna().any()
    k = k.assign(when=pd.Series(dict(when)), net=(k.g - k.fee) * k["size"]).sort_values("when"); e = k.net.groupby((k.when.diff() > 1440).cumsum()).sum(); together = k.groupby(k.when // 60).coin.transform("nunique") >= 10; days = (pd.Timestamp("2026-08-31") - pd.Timestamp(first)).days + 1
    g = lambda q, d: {"fills": len(q), "a day": round(len(q) / d, 2), "right, of 100": round(100 * float((q.g > 0).mean()), 1), "gain a fill after costs, bps": book.bps(q.net.sum() / q["size"].sum())}
    lo, hi = 0., 100.
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if fast.fall(x.v.to_numpy(), m) < .2 else (lo, m)
    return g(k, days) | {"by year": {int(y): g(q, 365) for y, q in k.groupby(k.day.dt.year)}, "separate falls": len(e), "that gain, of 100": round(100 * float((e > 0).mean())), "t by separate fall": round(float(e.mean() / e.std() * len(e) ** .5), 2), "fills with 10 coins or more in the hour, of 100": round(100 * float(together.mean())), "worst hour %": round(100 * float(x.v.rolling("60min").sum().min()), 1), "it ends": str(x.v.rolling("60min").sum().idxmin()), "worst day %": round(100 * float(x.v.rolling("1440min").sum().min()), 1), "worst fall %": round(100 * fast.fall(x.v.to_numpy(), 1), 1), "size for a 20 % worst fall": round(lo, 2), "most money at work %": round(100 * float(x.w.max())), "coins that earn": f"{int((k.groupby('coin').net.sum() > 0).sum())} of {k.coin.nunique()}"}
if __name__ == "__main__":
    out = {n: value(n, l, f) for n, l, f in (("Binance", sim.load, "2022-01-01"), ("Kraken mark", final.mark, "2022-03-24"), ("Kraken trades", final.kraken, "2022-03-24"))}
    print(json.dumps(out, indent=1)); (sim.HERE / "final_figures.json").write_text(json.dumps(out, indent=1) + "\n")
