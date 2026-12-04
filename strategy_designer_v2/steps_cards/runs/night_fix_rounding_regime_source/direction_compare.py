"""Defect 2's effect on the direction (NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md): for each set of books of the
stability check, before and after the fix, the twelve boxes by the money (target_box.by_money on its need and supply),
the ranking with the failed tries read tonight (target_box.ranking) and the loop's first target (the ranking's first box
above 0). Reads stability_before.json and stability_after.json.

  VENV_PYTHON runs/night_fix_rounding_regime_source/direction_compare.py     writes direction_compare.json
Why this cannot leak: finished records read after the fact.
"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import target_box as TB  # noqa: E402

failed = TB.failed_tries()
key = lambda d: {tuple(k.rsplit(" ", 1)): v for k, v in d.items()}
out = {"failed_tries": {f"{p} {s}": n for (p, s), n in failed.items()}, "sets": {}}
for label in ("before", "after"):
    for name, x in json.loads((HERE / f"stability_{label}.json").read_text())["sets"].items():
        m = TB.by_money(key(x["need"]), key(x["supply"]))
        rank = TB.ranking(m["table"], failed)
        first = next((r for r in rank if r["ranked"] > 0), None)
        out["sets"].setdefault(name, {})[label] = {
            "by_money": f"{m['box'][0]}, {m['box'][1]}" if m["box"] else None,
            "ranking_top3": [f"{r['regime']}, {r['side']} {r['ranked']} ({r['score']} / {1 + r['failed']})" for r in rank[:3]],
            "loop_first_target": f"{first['regime']}, {first['side']}" if first else None, "table": rank}
for name, d in out["sets"].items():
    print(name[:45].ljust(45), "|", d["before"]["loop_first_target"], d["before"]["ranking_top3"][:2], "->", d["after"]["loop_first_target"], d["after"]["ranking_top3"][:2])
(HERE / "direction_compare.json").write_text(json.dumps(out, indent=1))
