"""Runs beliefs.py: its rules, its bar and its answers are written there. test | count | run | table"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import beliefs as B; from beliefs import fast
OUT = HERE / "results"
def cut(px, n): return {k: (v.iloc[:n] if isinstance(v, pd.DataFrame) else v) for k, v in px.items()}
def made_up(bar, n=3000, coins=("BTC", "ETH", "LTC", "XRP", "BCH", "ADA", "ZEC"), seed=1):
    """prices drawn at random: the tests read no market result"""
    g = np.random.default_rng(seed); i = pd.date_range("2018-01-01", periods=n, freq=bar); m = g.standard_t(4, n) * .006; o = {k: {} for k in ("open", "high", "low", "close", "volume")}
    for c in coins:
        C = 9000 * np.exp(np.cumsum(m + g.standard_t(4, n) * .006)); O = np.r_[C[0], C[:-1]]; w = abs(g.standard_t(4, (2, n))) * .004; x = g.random(n) < .02
        for k, v in zip(o, (O, np.maximum(O, C) * (1 + w[0]), np.minimum(O, C) * (1 - w[1]), C, g.lognormal(0, 1, n))): v = v.copy(); v[x] = np.nan; o[k][c] = pd.Series(v, i)
    return {**{k: pd.DataFrame(v) for k, v in o.items()}, "bar": bar, "from": None}
def leak(a):
    name, bar = a; px = made_up(bar); p, q = B.signals(name, px); bad = []
    for n in (700, 1501, 2222, 2801):
        p2, q2 = B.signals(name, cut(px, n))
        if not (np.array_equal(p.iloc[:n].fillna(0).values, p2.fillna(0).values) and np.array_equal(q.iloc[:n].values, q2.values)): bad.append(n)
    return name, bar, B.moments(q), bad
def count(a):
    name, bar = a; p, q = B.signals(name, fast.panel(bar)); return name, bar, int((q != 0).sum().sum()), B.cases(name, q, p)
def timing(p, px, k):
    h, r, g, c, f, t, n = fast.run(p, px, k); live = h.ne(0).cumsum().gt(0).any(axis=1); d = ((h - h[live].mean()) * r).sum(axis=1).div(n).fillna(0)[live].resample("D").sum(); return round(float(d.mean() / d.std() * len(d) ** .5), 2)
def one(a):
    name, bar = a; px = fast.panel(bar); p, q = B.signals(name, px)
    if name == "cme_gap": px = {k: (v[["BTC"]] if isinstance(v, pd.DataFrame) else v) for k, v in px.items()}
    o = {"belief": name, "bar": bar, "signals": int((q != 0).sum().sum()), "moments": B.cases(name, q, p), "timing t": [timing(p, px, 0), timing(p, px, 1)]}
    for w, s in (("believed", 1), ("opposite", -1)): o[w] = fast.judge(p * s, px, f"{name} {bar} {w}", save=False, verbose=False)
    OUT.mkdir(exist_ok=True); (OUT / f"{name}_{bar}.json").write_text(json.dumps(o) + "\n"); return name, bar
def passes(j, T=3.6):
    a, l = j.get("as decided"), j.get("1 bar late")
    return bool(a and l and a["t"] and a["t"] >= T and (l["sharpe"] or 0) > 0 and sum((a["sharpe by year"].get(y, a["sharpe by year"].get(str(y))) or 0) > 0 for y in range(2018, 2022)) >= 3)
def answer(o):
    if o["moments"] < 20: return "too few to tell"
    if passes(o["believed"]): return "works"
    if passes(o["opposite"]): return "the opposite works"
    t, l = o["timing t"]; w = "" if t > 0 else " (opposite)"
    return "nothing" if not abs(t) >= 3.6 else (f"there, the fee eats it{w}" if t * l > 0 and abs(l) >= 2 else f"bounce{w}")
def table():
    R = [json.loads((OUT / f"{n}_{b}.json").read_text()) for n, b in B.VARIANTS]; L = ["| Belief | Bar | Signals | Moments | Right, of 100 | Gain a trade before / after costs, bps | Sharpe (t) after costs | One bar late | Opposite: Sharpe (t) | Timing t before costs, then one bar late | Answer |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for o in R:
        a, z, l = o["believed"]["as decided"], o["opposite"]["as decided"], o["believed"]["1 bar late"]
        L.append(f"| {o['belief']} | {o['bar']} | {o['signals']} | {o['moments']} | {a['right, of 100']} | {a['gain a trade before costs, bps of its size']} / {a['after costs']} | {a['sharpe']} ({a['t']}) | {l['sharpe']} | {z['sharpe']} ({z['t']}) | {o['timing t'][0]}, {o['timing t'][1]} | {answer(o)} |")
    (HERE / "TABLE.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
def pool(f, V=B.VARIANTS):
    with ProcessPoolExecutor(4) as ex: return list(ex.map(f, sorted(V, key=lambda v: v[1] != "1h")))
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "test":
        R = pool(leak); print(len(R), "rules x scales; an earlier position changed when later bars are cut:", [x[:2] + (x[3],) for x in R if x[3]], "| without any signal on made-up prices:", [x[:2] for x in R if not x[2]]); sys.exit(any(x[3] for x in R))
    if m == "count":
        n = 2 * len(B.VARIANTS) + B.MACHINE; print("variants:", 2 * len(B.VARIANTS), "+", B.MACHINE, "=", n); assert n <= 300
        for x in sorted(pool(count)): print(*x)
    if m == "run": print(len(pool(one, [v for v in B.VARIANTS if not (OUT / f"{v[0]}_{v[1]}.json").exists()])), "done")
    if m == "table": table()
