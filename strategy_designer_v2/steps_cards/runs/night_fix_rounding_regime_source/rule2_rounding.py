"""Defect 1's measure (NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md): rule 2 per box on today's convention, read on the
unrounded box return and on the return rounded to 5 decimals (as `boxes.csv` stores it), for every candidate of v8
and v11 (their union). Reads the box reader directly (`boxes.read_book`, unrounded), whatever the code of update.py.

  VENV_PYTHON runs/night_fix_rounding_regime_source/rule2_rounding.py      writes rule2_rounding.json
Why this cannot leak: finished records read after the fact; no decision reads what it writes.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import update as up, combine as cb, boxes as bx  # noqa: E402

rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
cand = {v: json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())["candidates"] for v in ("v8", "v11")}
keys = sorted(set(cand["v8"]) | set(cand["v11"]))
out = {"candidates": {v: len(k) for v, k in cand.items()}, "union": len(keys), "books": {}}
placed = []
for k in keys:
    res = bx.read_book(up.record_dir(rows[k]))
    if res is None:
        out["books"][k] = {"status": "no record"}; continue
    s5 = cb.common_step5(rows[k])
    rets = {f"{p} {s}": res["cells"][(p, s)]["return"] for p, s in res["boxes"]}
    exact = all(x is not None and x > 0 for x in rets.values())
    rounded = all(x is not None and round(x, 5) > 0 for x in rets.values())
    out["books"][k] = {"step5": s5, "boxes": rets, "pass_unrounded": bool(rets) and s5 == "confirmed" and exact,
                       "pass_rounded": bool(rets) and s5 == "confirmed" and rounded}
    placed += [(abs(x), k, b, x) for b, x in rets.items() if x is not None]
flips = {k: b for k, b in out["books"].items() if "pass_unrounded" in b and b["pass_unrounded"] != b["pass_rounded"]}
out["flips"] = flips
for v, ks in cand.items():
    out[v] = {"pass_rounded": sum(out["books"][k].get("pass_rounded", False) for k in ks),
              "pass_unrounded": sum(out["books"][k].get("pass_unrounded", False) for k in ks)}
out["placements"] = len(placed)
out["in_the_rounding_band"] = [{"key": k, "box": b, "return": x} for a, k, b, x in sorted(placed) if a < 0.5e-5]
out["closest_to_0"] = [{"key": k, "box": b, "return_bps": round(x * 1e4, 4)} for a, k, b, x in sorted(placed)[:10]]
(HERE / "rule2_rounding.json").write_text(json.dumps(out, indent=1))
print({v: out[v] for v in cand}, "flips:", len(flips), "in band:", len(out["in_the_rounding_band"]),
      "closest:", out["closest_to_0"][:3])
