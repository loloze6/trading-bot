"""B23 proof 3: step 3's regime on the real engine. From one plan with no regime (its config, the 'unknown' slot the
only one trading), one config per state (rising, falling, choppy, agitated, calm, falling calm) built by step 3's
`add_regime`; each run by step 4 (`run_backtest.py`) on BTC, ETH, ADA over the plan's folds. Per bar of the record: the
strategy may hold a position when the detector's regime is not the flat slot step 3 chose ('chop'); compared with the
bars the shared calculation (common/regime.py, the coin's daily closes) puts in that regime.
  python3 proof_engine.py PLAN.md OUT_DIR --python VENV_PYTHON
Why this cannot leak: the engine's detector and the shared calculation both read closes up to each bar."""
import json, subprocess, sys
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(STEPS / "common"), str(STEPS / "03_test_plan/helper")]
import regime as R, coins  # noqa: E402
import make_test_plan as m  # noqa: E402

plan, out, py = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[sys.argv.index("--python") + 1]
STATES = ("rising", "falling", "choppy", "agitated", "calm", "falling calm")
base = json.loads(plan.with_name(plan.stem + "_config.json").read_text())
total = {}
for name in STATES:
    pid = f"b23-{name.replace(' ', '-')}_1d"
    d = out / "plans"; d.mkdir(parents=True, exist_ok=True)
    cfg = m.add_regime(json.loads(json.dumps(base)), name, "1d")
    (d / f"{pid}_config.json").write_text(json.dumps(cfg, indent=2))
    (d / f"{pid}.md").write_text(plan.read_text().replace(f"Config: {plan.stem}_config.json", f"Config: {pid}_config.json"))
    rec = out / "backtests" / pid
    if not rec.exists():
        subprocess.run([py, str(STEPS / "04_backtest/helper/run_backtest.py"), str(d / f"{pid}.md"), "--python", py,
                        "--out-root", str(out / "backtests"), "--coins", "BTC, ETH, ADA"], check=True)
    n = diff = inside = 0
    for f in sorted(rec.glob("*/w*/bars.csv.gz")):
        b = pd.read_csv(f, usecols=["timestamp", "regime", "postRebalance_current_allocation"])
        day = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        st = R.daily_regime(f.parent.parent.name, coins.DATA)
        want = R.in_regime(st, name).reindex(day.values).fillna(False).values
        may = (b.regime != "chop").values
        held_out = ((b.postRebalance_current_allocation.abs() > 1e-9).values & ~want).sum()
        n += len(b); diff += int((may != want).sum()); inside += int(want.sum())
        total.setdefault(name, {"held_outside": 0})["held_outside"] += int(held_out)
    total[name].update({"bars": n, "in_regime": inside, "differ": diff})
    print(f"{name}: {n} bars compared, {inside} in the regime, {diff} differ; bars holding a position outside it: {total[name]['held_outside']}", flush=True)
(out / "proof_engine.json").write_text(json.dumps(total, indent=1))
