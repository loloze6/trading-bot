"""The element check's reading (runs/REGIME_RETEST_RUN.md): the 15 falling agitated books lost under the new rule,
with the trend alone, then the agitation alone, on the new rule. Step 6 only."""
import json, statistics as st
from pathlib import Path
HERE = Path(__file__).resolve().parent
keys = [r["key"] for r in json.loads((HERE / "element_check.json").read_text())]


def load(folder, key):
    f = HERE / folder / (key.replace("/", "__") + ".json")
    return json.loads(f.read_text()) if f.exists() else None


def val(s, name):
    return next((m["value"] for m in s.get("measures") or [] if m["measure"] == name), None)


cols = [("both old", lambda k: load("after", k)["before"]), ("trend new only", lambda k: (load("after_trend_only", k) or {}).get("after")),
        ("agitation new only", lambda k: (load("after_swing_only", k) or {}).get("after")), ("both new", lambda k: load("after", k)["after"])]
print(f"{'idea':52} " + " | ".join(f"{n:>24}" for n, _ in cols) + "   (Sharpe, Calmar, trades/day, pays)")
agg = {n: [] for n, _ in cols}
for k in keys:
    cells = []
    for n, f in cols:
        s = f(k)
        if not s:
            cells.append(f"{'not run yet':>24}"); continue
        agg[n].append(s)
        cells.append(f"{val(s, 'sharpe_min'):5.2f} {val(s, 'calmar_min'):5.2f} {val(s, 'trade_frequency_min'):6.3f} {'PAYS' if s['step6'] == 'profitable enough' else '  no'}")
    print(f"{k.split('/')[1][:52]:52} " + " | ".join(f"{c:>24}" for c in cells))
print()
for n, _ in cols:
    a = agg[n]
    if a:
        print(f"{n:20} n {len(a):2d}  pay {sum(s['step6'] == 'profitable enough' for s in a):2d}  median Sharpe {st.median(val(s, 'sharpe_min') for s in a):5.2f}  Calmar {st.median(val(s, 'calmar_min') for s in a):5.2f}  "
              f"trades/day {st.median(val(s, 'trade_frequency_min') for s in a):6.3f}  daily return in position {1e4 * st.median(val(s, 'avg_daily_return_min') for s in a):5.1f} bps")
