"""B23: the combination's update with the new boxes (the regime of common/regime.py), WITHOUT publishing a version:
v6's candidates through the same rules 1 to 5 (update.select) and the same measures (update.measure), in memory; v6's
stored books and weights measured by the same measures for comparison. Nothing is written but OUT.json.
  python3 portfolio_new_boxes.py OUT.json
Why this cannot leak: it reads finished records after the fact; each day's regime uses closes up to that day."""
import json, sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import update as up, combine as cb  # noqa: E402

p6 = json.loads((up.PORTFOLIOS / "v6" / "portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
keys = p6["candidates"]
_, weights, boxes, crowd, log = up.select(keys, rows)
w6 = {b["key"]: b["weight"] for b in p6["books"]}
out = {}
for name, w in (("v6 as stored", w6), ("new boxes", weights)):
    day, _ = cb.portfolio(w, rows, up.COMMON)
    m = up.measure(w, rows)["this version"]
    yearly = day.groupby(day.index.year).apply(lambda r: float((1 + r).prod() - 1))
    out[name] = {"books": {k: round(x, 4) for k, x in sorted(w.items(), key=lambda x: -x[1])},
                 "sharpe": m["sharpe"], "yearly": m["yearly"], "worst_fall": m["worst_fall"],
                 "by_year": {int(y): round(r, 4) for y, r in yearly.items()},
                 "falling_years": [int(y) for y, r in yearly.items() if r < 0]}
out["new boxes"]["boxes"] = {k: [f"{a} {b}" for a, b in v] for k, v in boxes.items()}
out["v6 boxes"] = {b["key"]: b["boxes"] for b in p6["books"]}
Path(sys.argv[1]).write_text(json.dumps(out, indent=1, default=str))
for name in ("v6 as stored", "new boxes"):
    o = out[name]
    print(f"{name}: {len(o['books'])} books, Sharpe {o['sharpe']}, yearly {o['yearly']:+.1%}, worst fall {o['worst_fall']:.1%}, falling years {o['falling_years']}")
print("kept in both:", len(set(out['v6 as stored']['books']) & set(out['new boxes']['books'])),
      "only v6:", sorted(set(out['v6 as stored']['books']) - set(out['new boxes']['books'])),
      "only new:", sorted(set(out['new boxes']['books']) - set(out['v6 as stored']['books'])))
