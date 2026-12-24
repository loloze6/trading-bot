"""Direction 19, outlook: the money on 2027-12-31.   VENV_PYTHON outlook/outlook.py test | run | reverse   -> outlook/tables/
RULES, written and committed before any draw. For the operator's report: no strategy, no choice.
- Days: bot_daily.csv.gz (the replay without hindsight, traded prices from 2022, 9.5 bps x the 82 % of trades sent, funding), 2022-01 to 2026-08. 372 days, 2026-12-25 to 2027-12-31, drawn as blocks of 30, 60 or 90 days (a third of the paths each), 20,000 paths, the same draws for every start and size.
- WORLDS, shown apart, never averaged: ALL = like 2022 to 2026-08; LATE = like 2025 to 2026-08; HALF = ALL with half its average gain, the swings kept (what a first unseen year gives, finding 33). Beside: MIX = the year is weak 4 times in 9 (days of 2022, 2025, 2026), else good
  (2023, 2024); OLD = 2018-09 to 2021 (flattered: the strategies were chosen on them).
- SIZES, in times the replay's unit, all set today and kept: LIVE = the live bot's daily swing (v8 at 0.9357: 0.876 % a day over 2022 to 2026-08); FALL20 = a 20 % worst fall on 2022 to 2026-08; HALF-MAX = half of the size that grows fastest on those days (the ceiling); MAX = that size itself, to show why not.
- The gain falls with the account: finding 13's yearly gain at FALL20, one order at a time as the bot does (55, 55, 47, 35, 20, 9 % at 1,000, 10,000, 100,000, 300,000, 1, 3 million; 10 million: -1, 2 points under finding 4's spread kept) or in 6 parts (55, 55, 54, 53, 42, 28; 13; the book refilling between
  them is ASSUMED): the loss of growth against 55 %, by day, read at the account x size / FALL20 (orders grow with both), between the points in log, and paid in proportion to the size. Above 10 million the 10 million figure, kept (flattering).
- MONEY WON = the end less all money put in. Added money (500 or 2,000 USD on the 1st of each month of 2027: 12 times) is counted apart. WORST FALL and LOSING HALF are read on the value of one unit (as a fund's share), so added money hides nothing. Losing half = the unit once under half of its start.
- Not in it: the live bot stops itself after a 40 % fall (shown: how often it would); falls inside the day; a liquidation (a path that loses everything stays at 0); taxes; the dollar against the euro; rounding of small orders at 538 USD.
- REVERSE: the start whose middle path wins 1,000,000 USD, by world, size, way of ordering; none if 100 million does not.
- TEST: with the average gain taken out of the days (0) and no capacity loss, the average path ends at the start (+/- its error), the middle one at or under it.
FIXED after the first test (2026-12-24): blocks that stop at the record's end draw its first and last days too seldom; with no gain in the days the average path then ended 0.7 to 1.5 % too high. The record is now closed on itself (its end followed by its start): each
  day is drawn as often.
EXPECTED: 538 USD: middle gain 100 to 250 USD in ALL, near 50 in LATE; 1,000,000 won: 0 in 20,000 from any start of the list; the start that wins it 1 time in 2: about 3 million in ALL with 6 parts, none with one order in LATE.
Why this can't leak: days already read; nothing is chosen on them but the sizes, said so."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent / "size")]; import mix, fast
T = HERE / "tables"; D = pd.date_range("2026-12-25", "2027-12-31"); N = len(D); PATHS = 20000; S = mix.rd(mix.F / "bot_daily.csv.gz", stop="2026-08-31"); A = S["2022":]
ACC = np.log([1e3, 1e4, 1e5, 3e5, 1e6, 3e6, 1e7]); CAP = {"one order": [55, 55, 47, 35, 20, 9, -1], "6 parts": [55, 55, 54, 53, 42, 28, 13]}; LOSS = {k: (np.log(1.55) - np.log1p(np.array(v) / 100)) / 365 for k, v in CAP.items()}
F20 = mix.at20(A); GR = np.linspace(1, 120, 1200); MAX = float(GR[np.argmax([np.log(np.maximum(1 + A.to_numpy() * g, 1e-9)).mean() for g in GR])]); LIVE = .00876 / A.std(); SIZES = {"LIVE": LIVE, "FALL20": F20, "HALF-MAX": MAX / 2, "MAX": MAX}
STARTS = {"538": (538, 0), "5,000": (5000, 0), "10,000": (10000, 0), "50,000": (50000, 0), "100,000": (100000, 0), "538 + 500 a month": (538, 500), "538 + 2,000 a month": (538, 2000)}
def blocks(a, rng, n=PATHS, days=N):
    out = np.empty((n, days), np.float32); i0 = 0
    for k, m in ((30, n // 3), (60, n // 3), (90, n - 2 * (n // 3))): i = rng.integers(0, len(a), (m, days // k + 1)); out[i0:i0 + m] = a[(i[:, :, None] + np.arange(k)).reshape(m, -1)[:, :days] % len(a)]; i0 += m
    return out
def worlds():
    r = lambda: np.random.default_rng(20271231); a = A.to_numpy(); al = blocks(a, r()); W = {"ALL": al, "LATE": blocks(S["2025":].to_numpy(), r()), "HALF": al - np.float32(a.mean() / 2)}; bad, good = (np.concatenate([S[str(y)].to_numpy() for y in ys]) for ys in ((2022, 2025, 2026), (2023, 2024))); g = r(); weak = g.random(PATHS) < 4 / 9; W["MIX"] = np.where(weak[:, None], blocks(bad, g), blocks(good, g)); W["OLD"] = blocks(S["2018-09":"2021"].to_numpy(), r()); return W
def go(x, size, start, add=0, way="one order", loss=True):
    """end money, worst fall and lowest value of the unit"""
    m = np.full(len(x), float(start)); u = np.ones(len(x)); top = u.copy(); wf = np.zeros(len(x)); low = u.copy(); L = LOSS[way]; first = (D.day == 1) & (D.year == 2027)
    for t in range(x.shape[1]):
        if add and first[t]: m += add
        g = size * x[:, t]
        if loss: g = g - np.interp(np.log(np.maximum(m * size / F20, 1)), ACC, L) * size / F20
        g = 1 + np.maximum(g, -1); m *= g; u *= g; top = np.maximum(top, u); wf = np.maximum(wf, 1 - u / top); low = np.minimum(low, u)
    return m, wf, low
def tell(x, s, k, way):
    st, add = STARTS[k]; m, wf, low = go(x, SIZES[s], st, add, way); put = st + 12 * add; w = m - put; q = [float(np.quantile(w, p)) for p in (.1, .5, .9)]; return {"put in": put, "won: 1 in 10 worst, middle, 1 in 10 best": [round(v) for v in q], "won %, middle": round(100 * q[1] / put, 1), "worst fall on the way %: middle, 1 in 10 worst": [round(100 * float(np.quantile(wf, p)), 1) for p in (.5, .9)], "ends with less than put in, of 100": round(100 * float((w < 0).mean()), 1), "loses half, of 100": round(100 * float((low < .5).mean()), 2), "a 40 % fall (the live stop), of 100": round(100 * float((wf >= .4).mean()), 2), "wins 1,000,000, of 100": round(100 * float((w >= 1e6).mean()), 2)}
if __name__ == "__main__":
    print("days drawn from:", len(A), "| sizes:", {k: round(v, 1) for k, v in SIZES.items()}, "| days to 2027-12-31:", N)
    if sys.argv[1] == "test":
        z = blocks((A - A.mean()).to_numpy(), np.random.default_rng(1)); m0 = z.mean()
        for s in ("LIVE", "FALL20"): m, wf, _ = go(z, SIZES[s], 1000., loss=False); e = m.std() / len(m) ** .5; print(s, "no gain in the days: average end", round(m.mean(), 1), "+/-", round(2 * e, 1), "| middle", round(float(np.median(m)), 1), "| worst fall, middle %", round(100 * float(np.median(wf)), 1)); assert abs(m.mean() - 1000) < 3 * e + 1 and np.median(m) <= 1000
        m, *_ = go(np.zeros((3, N), np.float32), 1., 100., 10., loss=False); assert np.allclose(m, 220); g = go(np.full((1, N), .0005, np.float32), F20, 1e6)[0][0], go(np.full((1, N), .0005, np.float32), F20, 1e4)[0][0] * 100; assert g[0] < g[1]; print("added money is counted, a larger account earns less in share: ok"); sys.exit()
    W = worlds(); print({k: ["a year at FALL20 %", round(100 * float((1 + F20 * v.mean()) ** 365 - 1))] for k, v in W.items()})
    if sys.argv[1] == "run":
        R = {"sizes": SIZES}
        for w, x in W.items():
            for s in SIZES:
                for k in STARTS:
                    for way in CAP:
                        if way == "6 parts" and STARTS[k][0] < 50000: continue
                        R[f"{w} | {s} | {k} | {way}"] = tell(x, s, k, way)
        (T / "outlook.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
        for k, v in R.items():
            if "|" in k and "one order" in k and (" LIVE" in k or "FALL20" in k or "| 10,000 |" in k): print(k.replace(" | one order", ""), *v.values(), sep=" | ")
    if sys.argv[1] == "reverse":
        R = {}
        for w, x in W.items():
            x = x[::4]
            for s in ("LIVE", "FALL20", "HALF-MAX"):
                for way in CAP:
                    f = lambda st: float(np.median(go(x, SIZES[s], st, 0, way)[0])) - st; G = np.geomspace(1e5, 1e8, 25); v = [f(g) for g in G]; i = next((j for j, a in enumerate(v) if a >= 1e6), None); R[f"{w} | {s} | {way}"] = None if i is None else round(float(np.exp(np.interp(1e6, [v[i - 1], v[i]], np.log([G[i - 1], G[i]])))) if i else G[0], -4); print(w, s, way, R[f"{w} | {s} | {way}"], flush=True)
        (T / "reverse.json").write_text(json.dumps(R, indent=1) + "\n")
