"""F9, step 3's measured scale: the proof. A fixed input (a saved plan's own model answer, rebuilt from the plan and its
config: the config without what step 3's code adds, the sizing and the holding period) is given to make_test_plan.py in
place of the model call, so the run is the same each time. Run it on two copies of the code (the branch before the
change, and after) with --scale standard, and compare every file; then once with --scale measured, and list what
changes.

  VENV_PYTHON prove_step3.py HELPER_DIR OUT_DIR [--scale standard|measured]

HELPER_DIR: the 03_test_plan/helper folder of the code to run (a worktree of the commit before the change, or this one).
The ideas, briefs and plans read are this branch's (the same bytes on both).
"""
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
# the fixed inputs: (the idea file, the briefs folder, the saved plan whose model answer is replayed)
CASES = [
    ("02_ideation/night9_fallcalmfade_run/ideas/074-01.b1.d2_run-break-fade-steep-slide.md",
     "01_brief/night10_fallagishort_run/briefs",
     "03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md"),
    ("02_ideation/night11_riserun_run/ideas/092-01.e1.e1.e1_long-run-pause-continues.md",
     "01_brief/night11_riserun_run/briefs",
     "03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md"),
]
CRITERION = {"Horizon": "horizon", "Main measure": "main-measure", "Supporting check": "supporting-check",
             "Confirm": "confirm", "Reject": "reject", "Inconclusive": "inconclusive"}


def answer(plan_path):
    """The model's answer, rebuilt from a saved plan: its fidelity, forecast, config (without the code's additions)
    and criterion, in the format make_test_plan.parse reads."""
    text = plan_path.read_text()
    body = text.split("---", 2)[2]
    lines = []
    for part in ("Situation", "Comparison", "Outcome"):
        lines.append(f"- {part.lower()}: " + re.search(rf"^- {part}: (.+)$", body, re.M).group(1))
    lines.append("- verdict-transfer: " + re.search(r"^- Verdict transfer: (.+)$", body, re.M).group(1))
    lines.append("outcome: plan")
    lines.append("forecast: " + re.search(r"^Forecast: (.+)$", body, re.M).group(1))
    cfg = json.loads(plan_path.with_name(plan_path.stem + "_config.json").read_text())
    cfg["strategies"].pop("sizing", None)
    cfg["strategies"].pop("min_holding_bars", None)
    lines.append("config: " + json.dumps(cfg))
    crit = body.split("Criterion:", 1)[1]
    for label, key in CRITERION.items():
        m = re.search(rf"^- {label}: (.+)$", crit, re.M)
        if m:
            lines.append(f"{key}: {m.group(1)}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("helper", type=Path)
    a.add_argument("out", type=Path)
    a.add_argument("--scale", default=None)
    x = a.parse_args()
    sys.path.insert(0, str(x.helper.resolve()))
    import make_test_plan as M
    for idea, briefs, plan in CASES:
        M.call = lambda model, system, request, _a=answer(STEPS / plan): (_a, 0.0)   # the fixed input, no model call
        sys.argv = ["make_test_plan.py", str(STEPS / idea), "--briefs-dir", str(STEPS / briefs), "--plans-dir", str(x.out)]
        if x.scale:
            sys.argv += ["--scale", x.scale]
        M.main()
