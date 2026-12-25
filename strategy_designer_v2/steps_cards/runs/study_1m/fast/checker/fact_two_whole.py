"""The paired line of fact_two.py (v28 less v8 on the alike coins) with only the alike coins that have NO HOLE (two_holes.py: strategies with no row on a coin in a 4-month window of 2025-26, though they trade on nearly every coin).
  CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore fact_two_whole.py    -> fact_two_whole.json
A coin leaves BOTH portfolios for a quarter if one of the holed strategies has no row on it in a window touching that quarter; 2022-24 is left as it is. Everything else is fact_two.py's own code. The bot's 24 coins have no whole quarter in 2025-26: for them, my own run (two_verdict.py).
Written before the figure: the line HOLDS there if 2025-26 stays above 0; what it loses in precision is said. Which coins have holes was not decided by their gains. Why this can't leak: rows are counted; finished days to 2026-08-31."""
import glob; from pathlib import Path
import pandas as pd
P = Path(__file__).with_name("fact_two.py"); s = P.read_text(); cut = s.index('B = MA["mine"]; R = rows(B)'); exec(compile(s[:cut], str(P), "exec"))
HOLED = ["1368b9691ccb", "ac4f19e93ef6", "af0a2b52ce62", "af06c487fc3d", "9aed89ffe373"]; d = pd.concat([pd.read_csv(f, usecols=["strategy", "day", "coin"], parse_dates=["day"]) for f in sorted(glob.glob(str(W2 / "tables/by_strategy_alike_*.csv.gz")))]); d = d[d.day >= "2025-01-01"]
wn = lambda t: (t.year, (t.month - 1) // 4); d["w"] = [wn(t) for t in d.day]; have = {k: set(zip(z.coin, z.w)) for k, z in d[d.strategy.isin(HOLED + ["61d18dd60d57"])].groupby("strategy")}
def whole(M, S):
    R = {}
    for q, m in M.items():
        if q < "2025": R[q] = m; continue
        t = pd.Timestamp(q); W = {wn(t + pd.DateOffset(months=i)) for i in range(3) if t + pd.DateOffset(months=i) <= Z}; R[q] = {c: [a for a in v if all((a, w) in have.get(k, ()) for k in S for w in W)] for c, v in m.items()}
    return R
O = {}; small = dict(list(PER.items())[:4]) | {"2025": PER["2025"], "2026": PER["2026"]}
for n, M in (("as the files are", MA["mine"]), ("only coins without a hole in the five", whole(MA["mine"], HOLED)), ("the holed coins only, 2025-26 (what the hole does)", {q: ({c: [a for a in v if a not in whole(MA["mine"], HOLED)[q][c]] for c, v in m.items()} if q >= "2025" else m) for q, m in MA["mine"].items()}), ("theirs, without a hole", whole(TH, HOLED)), ("5 nearest, without a hole", whole(MA["5 nearest"], HOLED)), ("without a hole in the five nor in 61d18", whole(MA["mine"], HOLED + ["61d18dd60d57"]))):
    r = rows(M); k = swing(M, "alike"); v = r["v28 alike"] * k - r["v8 alike"]; x = r.q >= "2025"; a, b = book(M, "alike", "v28") * k, book(M, "alike", "v8"); s = (365e3 * (a - b)).sort_values()
    G = rows(M, "gross"); O[n] = {"coin-quarters 2025-26, coins, alike coins": [int(x.sum()), int(r[x].coin.nunique()), len({z for q in QS if q >= "2025" for y in M[q].values() for z in y})], "times": round(k, 3), "v28 less v8": say(r, v, small), "before costs": say(G, G["v28 alike"] * k - G["v8 alike"], {"2025-26": PER["2025-26"], "2022-26": PER["2022-26"]}), "v8, v28 2025-26": [round(eu(r[x], r[c][x]), 1) for c in ("v8 alike", "v28 alike")], "without its 10 best days; without 10 best and 10 worst": [round(float(s[:-10].mean()), 1), round(float(s[10:-10].mean()), 1)]}
Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
for n, z in O.items(): print(n, "\n  " + "\n  ".join(f"{x}: {y}" for x, y in z.items()))
