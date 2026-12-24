"""Direction 27, savings: what money added each month and time do by themselves, beside the other levers.   STUDY_CACHE=DIR VENV_PYTHON savings/savings.py test | run   -> savings/tables/
RULES, written and committed before any draw at the corrected cost (2026-12-24). No strategy, no choice.
- Days, blocks and worlds are outlook.py's (direction 19): 20,000 paths, blocks of 30, 60, 90 days of 2022-01 to 2026-08. ALL = like 2022-26; HALF = ALL with half its average gain; LATE = like 2025-26. Shown apart, never averaged.
- THE CORRECTED COST: the days are the replay's with each coin's and year's own cost for orders of 250 USD (cost_by_year.py) in place of 9.5 bps. Orders grow with account x size: finding 13 gives, at the outlook's FALL20 size, about 240 USD an order at 10,000 USD and
  2,300 at 100,000. So: nothing more to pay up to 10,000; at 100,000 the average daily difference between the 250 and the 2,500 USD costs, on the world's own days; between, in log; above 100,000 finding 13's further loss is added.
- SIZE: today's (LIVE of the outlook), kept.
- MONEY: 538 or 10,000 USD at the start (2026-12-25), and 0, 100, 300, 1,000 USD on the 1st of each month: 12, 36, 60 times. Read after 1, 3 and 5 years on the same paths. MONEY WON = the end less all the money put in. The worst fall is read on one unit, so added money hides nothing.
- LEVERS, one at a time, over 3 years, from two starting points: A = 538 USD and nothing added (the live bot now); B = 10,000 USD and 300 a month (where a lever in per cent has something to work on):
  1. 100 USD more a month; 2. 10,000 USD more at the start; 3. costs of 6 bps instead of 9.5: every cost x 6 / 9.5; 4. a size of 1.6 times today's; 5. a second book as good as the bot and unlinked to it: other draws of the same world, each book at 1 / root 2 of today's size, so the
  total swings as much as today; 5b. the same, both at today's full size.
  Middle result, 1 in 10 worst, and the middle one's difference from the starting point.
- TESTS: (a) outlook.py's own published table comes back exactly at its old cost, and my walk through the days gives the same figures on its draws; (b) with no average gain in the days, the average end is the money put in; (c) with no gain and no swing, the end is the money put in; (d) at the new cost the days give +47 % a year as published.
EXPECTED: from 538 the money added is nearly all of the end: 100 a month for 3 years puts in 3,600 and wins under 1,000. From 10,000 time counts more than the 100 a month. For A the largest lever is the start (it is 19 times the account); for B the size or the second book; the cost lever is the smallest but one.
LIMITS, known before: ALL carries 2022's and 2023's dear costs (13 to 15 bps; 9.6 in 2026), so it is a little hard on the future; 5 years drawn from 20 months (LATE) or 56 (ALL) understate how different the future can be; taxes, euro, falls inside the day, the live stop at 40 %, orders too small to round at 538 USD: not in it.
Why this can't leak: days already read; nothing is chosen on them."""
import contextlib, io, json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "outlook"), str(HERE.parents[1])]
import outlook as O
YEARS = {1: 365, 3: 1096, 5: 1826}; DAYS = pd.date_range("2026-12-25", periods=1826); T = HERE / "tables"; WORLDS = ("ALL", "HALF", "LATE"); NAMES = {"ALL": "like 2022-26", "HALF": "half of it", "LATE": "like 2025-26"}
def days():
    """the daily gains at size 1 for orders of 250 and 2,500 USD, and both with every cost x 6 / 9.5"""
    with contextlib.redirect_stdout(io.StringIO()): import cost_by_year as C
    s, l = C.own(C.small), C.own(C.large); return {n: (C.book(s * k), C.book(l * k)) for n, k in (("own", 1.), ("cheap", 6 / 9.5))}
def world(w, d250, d2500, seed, n=O.PATHS, length=1826):
    a, b = (x["2025":] if w == "LATE" else x for x in (d250, d2500)); x = O.blocks(a.to_numpy(), np.random.default_rng(seed), n, length); return (x - np.float32(a.mean() / 2) if w == "HALF" else x), float((a - b).mean())
def curve(extra):
    """loss a day at the FALL20 size, by account: 0 to 10,000, `extra` x size at 100,000, finding 13's further loss above"""
    L = O.LOSS["one order"]; return np.r_[0., 0., O.F20 * extra + np.r_[0., L[3:] - L[2]]]
def walk(books, start, add=0, loss=None, when=DAYS, stops=(365, 1096, 1826)):
    """books: [(days, size)]. At each stop: end money, money put in, worst fall of the unit so far."""
    n = len(books[0][0]); m = np.full(n, float(start)); u = np.ones(n); top = u.copy(); wf = np.zeros(n); put = float(start); out = {}; first = when.day == 1
    for t in range(max(stops)):
        if add and first[t]: m += add; put += add
        g = 0.
        for x, s in books:
            g = g + s * x[:, t]
            if loss is not None: g = g - np.interp(np.log(np.maximum(m * s / O.F20, 1)), O.ACC, loss) * s / O.F20
        g = 1 + np.maximum(g, -1); m = m * g; u = u * g; top = np.maximum(top, u); wf = np.maximum(wf, 1 - u / top)
        if t + 1 in stops: out[t + 1] = (m.copy(), put, wf.copy())
    return out
def tell(r):
    m, put, wf = r; w = m - put; q = np.quantile(w, (.1, .5, .9)); return {"put in": round(put), "won: 1 in 10 worst, middle, 1 in 10 best": [round(float(v)) for v in q], "end, middle": round(put + float(q[1])), "ends with less than put in, of 100": round(100 * float((w < 0).mean()), 1), "worst fall on the way %: middle, 1 in 10 worst": [round(100 * float(np.quantile(wf, p)), 1) for p in (.5, .9)]}
def one(w):
    D = days(); L = O.LIVE; x, e = world(w, *D["own"], 20271231); loss = curve(e); R = {}
    for st in (538, 10000):
        for add in (0, 100, 300, 1000):
            r = walk([(x, L)], st, add, loss)
            for y, d in YEARS.items(): R[f"{w} | {st} | {add} a month | {y} y"] = tell(r[d])
    c, ec = world(w, *D["cheap"], 20271231); x2, _ = world(w, *D["own"], 7); s3 = (1096,); r2 = 2 ** .5
    for base, (st, add) in {"A": (538, 0), "B": (10000, 300)}.items():
        for name, a in {"as it is": ([(x, L)], st, add, loss), "100 more a month": ([(x, L)], st, add + 100, loss), "10,000 more at the start": ([(x, L)], st + 10000, add, loss), "costs 6 instead of 9.5": ([(c, L)], st, add, curve(ec)), "size x 1.6": ([(x, 1.6 * L)], st, add, loss),
                        "a second book, same total swing": ([(x, L / r2), (x2, L / r2)], st, add, loss), "a second book, both at full size": ([(x, L), (x2, L)], st, add, loss)}.items(): R[f"lever | {w} | {base} | {name}"] = tell(walk(*a, stops=s3)[1096])
    return R
def test():
    pub = json.loads((O.T / "outlook.json").read_text()); W = O.worlds(); bad = 0; seen = 0
    for w in WORLDS:
        for s in ("LIVE", "FALL20"):
            for k, (st, add) in O.STARTS.items():
                p = pub[f"{w} | {s} | {k} | one order"]; t = O.tell(W[w], s, k, "one order"); seen += 1; bad += json.loads(json.dumps(t, default=float)) != p
                if s == "LIVE": m = tell(walk([(W[w], O.SIZES[s])], st, add, O.LOSS["one order"], O.D, (O.N,))[O.N]); assert m["won: 1 in 10 worst, middle, 1 in 10 best"] == p["won: 1 in 10 worst, middle, 1 in 10 best"] and m["put in"] == p["put in"], (w, k, m, p)
    print(f"(a) outlook's published lines: {seen - bad} of {seen} the same; my walk gives the same money on its draws, 21 of 21"); assert not bad
    d, big = days()["own"]; f = O.mix.at20(d); print("(d) a year at a 20 % worst fall, 250 / 2,500 USD orders:", round(100 * ((1 + f * d).prod() ** (365 / len(d)) - 1), 1), round(100 * ((1 + O.mix.at20(big) * big).prod() ** (365 / len(big)) - 1), 1), "| loss curve at 10,000 / 100,000 / 1,000,000, % a year at FALL20:", [round(36500 * float(v), 1) for v in curve(float((d - big).mean()))[[1, 2, 4]]])
    z = O.blocks((d - d.mean()).to_numpy(), np.random.default_rng(1), days=1826)
    for y, (m, put, _) in walk([(z, O.LIVE)], 538, 100).items(): e = 2 * m.std() / len(m) ** .5; print(f"(b) no average gain, {y} days: put in {put:.0f}, average end {m.mean():.0f} +/- {e:.0f}, middle {np.median(m):.0f}"); assert abs(m.mean() - put) < 1.6 * e + 1
    for y, (m, put, _) in walk([(np.zeros((2, 1826), np.float32), 1.)], 538, 300).items(): assert np.allclose(m, put)
    assert [int((DAYS[:n].day == 1).sum()) for n in YEARS.values()] == [12, 36, 60]; print("(c) 12, 36, 60 payments, all there at the end: ok")
if __name__ == "__main__":
    if sys.argv[1] == "test": test(); sys.exit()
    with ProcessPoolExecutor(3) as ex: R = {k: v for r in ex.map(one, WORLDS) for k, v in r.items()}
    T.mkdir(exist_ok=True); (T / "savings.json").write_text(json.dumps(R, indent=1) + "\n")
    c = lambda v: (lambda q: f"{q[1]:,} ({q[0]:,}; {q[2]:,})")(v["won: 1 in 10 worst, middle, 1 in 10 best"]); o = ["Won, USD: middle (1 in 10 worst; 1 in 10 best)", "| Start | A month | Years | Put in | " + " | ".join(NAMES.values()) + " |", "|---|---|---|---|---|---|---|"]
    for st in (538, 10000):
        for add in (0, 100, 300, 1000):
            for y in YEARS: v = [R[f"{w} | {st} | {add} a month | {y} y"] for w in WORLDS]; o.append(f"| {st:,} | {add:,} | {y} | {v[0]['put in']:,} | " + " | ".join(map(c, v)) + " |")
    for b, t in (("A", "538 USD, nothing added"), ("B", "10,000 USD and 300 a month")):
        o += ["", f"Levers over 3 years from {t}. Won: middle (1 in 10 worst), [middle less the starting point's]", "| Lever | Put in | " + " | ".join(NAMES.values()) + " | Worst fall, middle |", "|---|---|---|---|---|---|"]
        for n in ("as it is", "100 more a month", "10,000 more at the start", "costs 6 instead of 9.5", "size x 1.6", "a second book, same total swing", "a second book, both at full size"):
            q = lambda w, n=n: R[f"lever | {w} | {b} | {n}"]; k = "won: 1 in 10 worst, middle, 1 in 10 best"; o.append(f"| {n} | {q('ALL')['put in']:,} | " + " | ".join(f"{q(w)[k][1]:,} ({q(w)[k][0]:,}) [{q(w)[k][1] - q(w, 'as it is')[k][1]:+,}]" for w in WORLDS) + " | " + " / ".join(str(q(w)["worst fall on the way %: middle, 1 in 10 worst"][0]) for w in WORLDS) + " |")
    (T / "savings.md").write_text("\n".join(o) + "\n"); print("\n".join(o))
