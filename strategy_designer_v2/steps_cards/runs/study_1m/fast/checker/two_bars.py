"""Three questions on v28 against v8: is its lead BEFORE costs real; is it its hourly part that costs; why is 2026 under 0 on my run and above on the author's files.
  CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore two_bars.py    -> two_bars.json
Same book as two_verdict.py (2022-24 the author's days, 2025-26 my run, live size, own costs, Kraken's mark left out). By bar length each part is netted by itself: the parts add up to a little less than the book.
Written before: the lead before costs is REAL if above 0 by 2 errors at equal swing in 2022-26 AND above 0 in 2022-24, in 2025-26 and without 2022. Both portfolios were chosen knowing these years. Taking a part out because it lost here would be choosing after the fact: described only. Why this can't leak: finished days to 2026-08-31."""
import sys; sys.argv.append("mix")
from two_live import *
Z = {}; X = {v: coin_days(v, True) for v in PF}; G = {v: mat(x.base) for v, x in X.items()}; N = {v: mat(x.base - x.true * x.c) for v, x in X.items()}
for n, M in (("before costs", G), ("after costs", N)):
    k = float(M["v8"].mean(axis=1).std() / M["v28"].mean(axis=1).std()); Z[f"v28 less v8, {n}, equal swing"] = say((M["v28"] * k).sub(M["v8"], fill_value=0)); Z[f"v28 less v8, {n}, as they are"] = say(M["v28"].sub(M["v8"], fill_value=0))
P = {p: PER[p] for p in ("2022-26", "2022-24", "2025-26", "2023", "2025", "2026")}
for v in PF:
    r = {}
    for b in ("1d", "4h", "1h"):
        x = coin_days(v, True, {k for k in WT[v] if BAR[k] == b}); x["true"] = x.true if "true" in x else x.most; r[b] = {"weight": round(100 * sum(w for k, w in WT[v].items() if BAR[k] == b) / sum(WT[v].values()), 1), "before costs": say(mat(x.base), P), "after costs": say(mat(x.base - x.true * x.c), P), "traded a day %": round(100 * float(x.true.sum()) / len(days) / 24, 1)}
    Z[v + " by bar"] = r
HO = ["1368b9691ccb", "ac4f19e93ef6", "af0a2b52ce62", "af06c487fc3d", "9aed89ffe373", "61d18dd60d57"]; w = set(BAR) - set(HO); q = {p: PER[p] for p in ("2025", "2026", "2025-26")}
for v in PF:
    x, y = X[v], coin_days(v, True, w); Z[f"{v}, 2025-26, my run, daily trades netted: all; without the six holed strategies"] = [say(mat(z.base - z.most * z.c), q) for z in (x, y)]
Path(__file__).with_name("two_bars.json").write_text(json.dumps(Z, indent=1) + "\n")
for n, z in Z.items(): print(n, "" if isinstance(z, list) else "", z if not isinstance(z, dict) or "1d" not in z else "\n   " + "\n   ".join(f"{a}: {b}" for a, b in z.items()))
