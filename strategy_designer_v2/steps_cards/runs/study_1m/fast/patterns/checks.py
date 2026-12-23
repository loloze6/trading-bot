"""Checks on the two variants that passed (written after TABLE.md, committed before these are run, 2026-12-24).   VENV_PYTHON -W ignore patterns/checks.py run
1. BINANCE (written in beliefs.py before any result): the same rule, nothing changed, on Binance's own candles (from 2017-11). It must pass the same bar: t 3.6, earning one bar late, 3 of 4 years.
   The figure on Kraken over the same days is shown beside it, so that a shorter period is not taken for a failure of the prices.
2. NEIGHBOURS (BRIEFS.md rule 11), each setting a third shorter and longer, one at a time; most must have a Sharpe above 0 after costs; none may replace the variant. alike_own 1h: shape 16, 36
   bars; following 4, 9 bars (and the holding with it); 133, 300 neighbours. turn_month: days before the month's end 1 (2: none shorter exists), days after 2, 4.
3. DOUBLE COST: Sharpe at 19 bps a side, above 0.
4. TURN OF THE MONTH ONLY: is it the date, or the years' rise? The same four days in a row placed at each of the other starts in the month (27 of them: controls, not variants). The date is
   said real if it is the best or second best start of 28, and its gain a day over the other days has t of 2.5 or more.
Also shown on Binance, no pass mark, to tell a bounce of thin trades from a behaviour: engulfing 1h, inside 1h, round_cross 1h, breakout_vol 1h, and the machine's other variants.
Why this can't leak: the rules are beliefs.py's and shapes.py's, unchanged; both price sources stop at 2021-12-31."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "scales/share")]
import numpy as np, pandas as pd, candles, beliefs as B, run_beliefs as R, shapes as M; from beliefs import fast
def since(px, d): return {**{k: (v[d:] if isinstance(v, pd.DataFrame) else v) for k, v in px.items()}}
def short(j, p, px):
    a, l = j["as decided"], j["1 bar late"]; h, r, g, c, f, t, n = fast.run(p, px, 0, cost=2 * fast.COST); d = (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()
    return {"t": a["t"], "sharpe": a["sharpe"], "late": l["sharpe"], "double cost": fast.sh(d), "years": a["sharpe by year"], "right": a["right, of 100"], "bps before": a["gain a trade before costs, bps of its size"], "after": a["after costs"], "trades a day": a["trades a day"], "timing t": [R.timing(p, px, 0), R.timing(p, px, 1)], "passes": R.passes(j)}
SRC = {}
def get(src, b):
    if (src, b) not in SRC: SRC[src, b] = candles.panel(b) if src == "binance" else fast.panel(b)
    return SRC[src, b]
def job(a):
    what, src, kw = a
    if what[0] in B.SCALES:
        name, bar = what; px = get(src, bar); p = turn(px, kw["before"], kw["after"]) if kw else B.signals(name, px)[0]
    else:
        kind, bar = what; [setattr(M, k, v) for k, v in {"N": 24, "F": 6, "K": 200, **kw}.items()]; M.load({b: get(src, b) for b in (["1h"] if kind == "alike_own" and bar == "1h" else M.BARS)}); px = M.PX[bar]; p = M.position(M.DATA[bar][0], M.decide(kind, bar, M.DATA), px)
    way = -1 if what in (("engulfing", "1h"), ("inside", "1h"), ("round_cross", "1h")) else 1; p = p * way
    o = {"what": f"{what[0]} {what[1]}{' opposite' if way < 0 else ''}", "prices": src, "changed": kw, **short(fast.judge(p, px, "x", save=False, verbose=False), p, px)}
    if src == "kraken" and not kw: q = since(px, "2017-11-15"); o["from 2017-11-15"] = short(fast.judge(p["2017-11-15":], q, "x", save=False, verbose=False), p["2017-11-15":], q)
    return o
def turn(px, before, after):
    I = px["close"].index; n = I + pd.Timedelta("1D"); on = (n.day <= after) | (n.day > n.days_in_month - before); return pd.DataFrame(np.repeat(on[:, None] * 1., px["close"].shape[1], 1), I, px["close"].columns).where(px["close"].notna(), 0)
def dates(src):
    px = get(src, "1d"); h, r, g, c, f, t, n = fast.run(px["close"].notna() * 1., px); m = (g.sum(axis=1) / n).dropna(); k = np.where(m.index.day <= 14, m.index.day - 1, m.index.day - m.index.days_in_month - 1)      # 0 = the 1st, -1 = the last day; a middle day is left out in long months
    s = pd.Series(k, m.index); order = list(range(0, 14)) + list(range(-14, 0)); gain = {}
    for i, st in enumerate(order): w = [order[(i + j) % 28] for j in range(4)]; x = s.isin(w); a, b = m[x], m[~x]; gain[st] = (round(1e4 * (a.mean() - b.mean()), 1), round(float((a.mean() - b.mean()) / (a.var() / len(a) + b.var() / len(b)) ** .5), 2))
    top = sorted(gain, key=lambda q: -gain[q][0]); return {"prices": src, "gain a day over the other days, bps, and its t": gain[-1], "place of 28": top.index(-1) + 1, "best starts": {str(q): gain[q] for q in top[:4]}}
if __name__ == "__main__":
    A = ("alike_own", "1h"); T = ("turn_month", "1d"); near = [(A, {"N": 16}), (A, {"N": 36}), (A, {"F": 4}), (A, {"F": 9}), (A, {"K": 133}), (A, {"K": 300}), (T, {"before": 2, "after": 3}), (T, {"before": 1, "after": 2}), (T, {"before": 1, "after": 4})]
    J = [(A, "binance", {}), (A, "kraken", {}), (T, "binance", {}), (T, "kraken", {})] + [(w, "kraken", k) for w, k in near] + [((n, "1h"), "binance", {}) for n in ("engulfing", "inside", "round_cross", "breakout_vol")] + [((k, b), "binance", {}) for k, b in (("alike_all", "1h"), ("groups", "1h"), ("alike_own", "4h"), ("alike_all", "4h"), ("groups", "4h"), ("alike_all", "1d"))]
    with ProcessPoolExecutor(4) as ex: O = list(ex.map(job, J)); D = list(ex.map(dates, ("kraken", "binance")))
    (HERE / "results/checks.json").write_text(json.dumps({"checks": O, "dates": D}, indent=0) + "\n")
    for o in O:
        print(o["what"], o["prices"], o["changed"] or "", *(f"| {k} {o[k]}" for k in ("sharpe", "t", "late", "double cost", "right", "bps before", "after", "timing t", "passes")), "|", list(o["years"].values()))
        if "from 2017-11-15" in o: q = o["from 2017-11-15"]; print("     kraken, the same days:", {k: q[k] for k in ("sharpe", "t", "late", "bps before", "after")})
    for d in D: print(d)
