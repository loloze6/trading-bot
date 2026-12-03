"""The proof of the direction read on every window (runs/DIRECTION_EVERY_WINDOW_BUILD_RUN.md): v8's twelve boxes, the
published analysis (the weak windows) against a rerun into a scratch folder (every window), each with the failed tries
read now and the ranking `auto` and the research loop read (common/direction.md); the analysis's other files compared
byte for byte.

  VENV_PYTHON runs/direction_every_window/proof.py SCRATCH     (SCRATCH: analyse_portfolio.py v8 --out SCRATCH/v8_new)
"""
import filecmp, json, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "common"))
import target_box as TB  # noqa: E402

new_dir = Path(sys.argv[1]) / "v8_new"
pub = STEPS / "orchestration" / "portfolio_analysis" / "v8"
old, new = (json.loads((d / "direction.json").read_text()) for d in (pub, new_dir))
failed = TB.failed_tries()
out = ["# v8: the direction on the weak windows (published) against every window (rerun)", "",
       "| File | Published v8 against the rerun |", "|---|---|"]
out += [f"| {f} | {'byte-identical' if filecmp.cmp(pub / f, new_dir / f, shallow=False) else 'differs'} |"
        for f in ("periods.csv", "contributions.csv.gz", "supply.csv", "direction.json", "analysis.md")]
for name, d in (("Old: the weak windows", old), ("New: every window", new)):
    out += ["", f"## {name}: the analysis's box {TB.box_name(d) if d['regime'] else 'none'}; kinds "
            + "; ".join(f"{q}: {', '.join(k['values'])}" for q, k in d["kinds"].items()), "",
            "| Rank | Box | Need | Supply | Score (money left) | Failed tries | Ranked = score / (1 + failed) |",
            "|---|---|---|---|---|---|---|"]
    out += [f"| {i} | {r['regime']}, {r['side']} | {r['need']:+.2f} | {r['supply']:+.2f} | {r['score']:+.2f} | "
            f"{r['failed']} | {r['ranked']:+.2f} |" for i, r in enumerate(TB.ranking(d["table"], failed), 1)]
w = new["with_weak_windows_only"]
out += ["", f"Beside (new file, `with_weak_windows_only`): {w['regime']}, {w['side']}; its table equals the published "
        f"one: {w['table'] == old['table']}. `need_from`: {new['need_from']}."]
(Path(__file__).parent / "out" / "proof.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
