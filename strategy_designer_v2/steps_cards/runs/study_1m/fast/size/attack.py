"""Trying to break STATE SIGN (sign2.py `ends`) on the 124 other coins and on the 25 of Binance: written after its result; no new variant, nothing chosen from it.   VENV_PYTHON attack.py   -> attack.json
Rebuilt here with its own accounting (plain sums, no fast.run): size decided at the close of a 4-hour bar, earning from the next bar, equal money over the coins of the list."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import minutes, orders, states, fast, candles, sign2
from breaks import HERE
t_ = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2); FUND = .000237 / 6
def book(p, C4, ok4, cost=9.5e-4, fund=FUND, late=0):
    """gain by day; p: size decided at the bar's close"""
    r = C4.pct_change(fill_method=None).fillna(0); n = ok4.sum(axis=1).replace(0, np.nan); w = p.where(ok4, 0).fillna(0).div(n, axis=0).fillna(0); h = w.shift(1 + late).fillna(0); g = h * r; c = h.diff().abs().fillna(0) * cost; f = h * fund; return g, c, f, h
def flipped(a): c, k = a; t0, M = minutes.load(c, k); return states.hours(t0, orders.flip(M, 77 + sum(map(ord, c)))).close
if __name__ == "__main__":
    C, ok = sign2.others(); ref = sign2.ratio(candles.panel("1h")["close"])[0]; at4 = lambda x: x[x.index.hour % 4 == 0]; R = {}
    B = candles.panel("1h")["close"]; sets = {"others": (C, at4(ok), C.resample("4h").last()), "the 25 on Binance": (B, at4(B.notna()), B.resample("4h").last())}
    for name, (H, k4, C4) in sets.items():
        k4 = k4["2018":].reindex(C4["2018":].index).fillna(False).astype(bool); p = sign2.signal(H, "ends", ref=ref).reindex(k4.index).fillna(0); C4 = C4["2018":]; day = lambda x: x.sum(axis=1).resample("D").sum()
        g, c, f, h = book(p, C4, k4); net = g - c - f; d = day(net); print(f"\n{name}: sharpe {fast.sh(d)} t {t_(d)}"); o = {"sharpe": fast.sh(d), "t": t_(d)}
        for s, m in (("longs", h > 0), ("shorts", h < 0)): z = (g - f).where(m, 0); cc = (c.where(m | m.shift(-1, fill_value=False), 0)); q = day(z - cc); o[s] = [fast.sh(q), round(100 * q.sum(), 1)]; print(s, "sharpe, total %", o[s])
        s = d.sort_values(ascending=False); o["total %"] = round(100 * d.sum(), 1); o["best 5, 10, 20 days %"] = [round(100 * s[:n].sum(), 1) for n in (5, 10, 20)]; o["worst 5, 10, 20 days %"] = [round(100 * s[-n:].sum(), 1) for n in (5, 10, 20)]
        q = net.sum().sort_values(ascending=False); o["best coins %"] = {a: round(100 * v, 1) for a, v in q[:6].items()}; o["without the best 5 coins, t"] = t_(day(net.drop(columns=q.index[:5]))); o["without the best 10 days, t"] = t_(s[10:]); o["months up"] = f"{int((d.resample('ME').sum() > 0).sum())} of {len(d.resample('ME').sum())}"
        for lab, kw in {"cost 20 bps a side": {"cost": 2e-3}, "cost 30 bps a side": {"cost": 3e-3}, "one bar late": {"late": 1}, "2 bars late": {"late": 2}, "6 bars late": {"late": 6}}.items(): a = book(p, C4, k4, **kw); z = day(a[0] - a[1] - a[2]); o[lab] = [fast.sh(z), t_(z)]
        z = day(g - c - h.abs() * 5 * FUND); o["funding 5 times larger and always against us"] = [fast.sh(z), t_(z)]
        r = np.log(C4).diff(); o["one bar's move cut at 20 %"] = t_(day(h * C4.pct_change(fill_method=None).fillna(0).clip(-.2, .2) - c - f)); o["turned a day, of the account"] = round(float(h.diff().abs().sum(axis=1).resample("D").sum().mean()), 3); R[name] = o
        for k, v in o.items(): print("  ", k, v)
    cs = sorted(p.stem for p in (minutes.DIR / "other").glob("*.npz"))
    with ProcessPoolExecutor(4) as ex: X = pd.concat(dict(zip(cs, ex.map(flipped, [(c, "other") for c in cs]))), axis=1).asfreq("h")[:fast.CHOOSE].reindex(columns=C.columns)
    k4 = at4(ok)["2018":]; p = sign2.signal(X, "ends", ref=ref).reindex(k4.index).fillna(0); g, c, f, h = book(p, X.resample("4h").last()["2018":], k4); d = (g - c - f).sum(axis=1).resample("D").sum(); R["ways at random"] = [fast.sh(g.sum(axis=1).resample("D").sum()), fast.sh(d)]; print("\nways at random, others: sharpe before costs, after", R["ways at random"])
    (HERE / "attack.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
