"""The regime retest's reading (runs/REGIME_RETEST_RUN.md): before against after, from the files in after/."""
import json, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows = [json.loads(f.read_text()) for f in sorted((HERE / "after").glob("*.json"))]
order = json.loads((HERE / "order.json").read_text())
daily = [r for r in order if r["key"].endswith("_1d")]
print(f"{len(rows)} ideas reread of {len(daily)} daily ideas ({len(order)} in all)")


def pays(s):
    return s["step5"] == "confirmed" and s["step6"] == "profitable enough"


def table(name, sel):
    sel = list(sel)
    if not sel:
        return
    b, a = collections.Counter(r["before"]["step5"] for r in sel), collections.Counter(r["after"]["step5"] for r in sel)
    cw = sum(r["after"]["coin_windows"] for r in sel) / max(1, sum(r["before"]["coin_windows"] for r in sel))
    print(f"\n{name}: {len(sel)} ideas; coin-windows after / before: {100 * cw:.0f} %")
    for k in sorted(set(b) | set(a), key=str):
        print(f"  {str(k):16} before {b[k]:4d}   after {a[k]:4d}")
    print(f"  confirmed and profitable enough: before {sum(pays(r['before']) for r in sel)}, after {sum(pays(r['after']) for r in sel)}")
    moved = collections.Counter((r["before"]["step5"], r["after"]["step5"]) for r in sel)
    print("  moves:", "; ".join(f"{x} -> {y}: {n}" for (x, y), n in moved.most_common(8)))


table("all", rows)
for t in ("falling", "choppy", "rising", None):
    table(f"trend {t}", (r for r in rows if r["trend"] == t))
table("names an agitation", (r for r in rows if r["swing"]))
table("names a trend alone", (r for r in rows if not r["swing"]))
new = [r for r in rows if pays(r["after"]) and not pays(r["before"])]
print("\nnewly confirmed and profitable:"); [print("  ", r["key"], r["trend"], r["swing"], "t", r["after"]["t"]) for r in new]
