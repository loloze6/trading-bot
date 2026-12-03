"""The admission that raised the question: v10 (v8's set + 103-02, by the rules) against v8, on each half, each at its
own scale read on that half; and what "v10 without 103-02" (by the rules) holds. Readings of finished records only."""
import json, sys
from pathlib import Path
sys.argv = sys.argv[:1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import measure as M
from scipy.stats import binom
P = lambda v: json.loads((M.up.PORTFOLIOS / v / "portfolio.json").read_text())
w8 = {b["key"]: b["weight"] for b in P("v8")["books"]}
B = M.Builder(P("v10")["candidates"])
w10, d10 = B.weights()
k103 = next(k for k in w10 if "103-02.g1.d1.b1_" in k)
wno, _ = B.weights({k103})
print("v10 without 103-02, by the rules: entered", [M.short(k) for k in set(wno) - set(w8)], "left", [M.short(k) for k in set(w8) - set(wno)],
      "weights differing from v8:", {M.short(k): (w8.get(k), round(x, 4)) for k, x in wno.items() if abs(w8.get(k, 0) - x) > 1e-3})
d8, _ = M.cb.portfolio(w8, M.rows, M.up.COMMON)
wd = M.day_window(list(set(w8) | set(w10)))
out = {}
for part in ("whole", "first", "second"):
    a, b = M.half(d8, wd, part), M.half(d10, wd, part)
    ea, eb = M.windows_at_risk(a, wd), M.windows_at_risk(b, wd)
    j = ea.index.intersection(eb.index); n = len(j); beat = int((eb[j] > ea[j] + 1e-12).sum())
    out[part] = {"v8": M.summary(a), "v10": M.summary(b), "v10 beats v8 in": beat, "windows": n, "luck": round(float(binom.sf(beat - 1, n, 0.5)), 3)}
    print(f"{part}: v8 at 20 % {out[part]['v8']['at_20pct']:+.1%} (Sharpe {out[part]['v8']['sharpe']}), v10 {out[part]['v10']['at_20pct']:+.1%} "
          f"(Sharpe {out[part]['v10']['sharpe']}); v10 better in {beat} of {n} windows (luck {out[part]['luck']})")
(M.OUT / "v8_vs_v10.json").write_text(json.dumps(out, indent=1, default=str))
