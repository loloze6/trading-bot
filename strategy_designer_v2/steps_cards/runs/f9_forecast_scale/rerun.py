"""F9: rerun a v8 strategy's common record with its standardise targets changed, into a scratch folder (shared code
untouched: common_record.backtest and chart_files.write, used as they are). A variant is a name and, per component id,
the target to set (None: remove the param, so the engine's default 10).

  VENV_PYTHON rerun.py OUT_DIR VARIANT [VARIANT ...]     variants: see VARIANTS below

Writes OUT_DIR/<variant>/<id>/ (the record, chart_bars.csv.gz). A 1d record takes about 40 minutes here; 092-01 (4h)
would take hours, so its variants are emulated (emulate.py), checked on 074-01. Why this cannot leak: the same engine and windows as
the committed record; only the scale of a component changes (a constant), never which data it reads.
"""
import json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/common_record/helper"))
sys.path.insert(0, str(STEPS / "04_backtest/helper"))
import common_record as cr  # noqa: E402
import chart_files  # noqa: E402

P074 = STEPS / "03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md"
# variant -> (plan, {component id: target, None = the default 10})
VARIANTS = {
    "074_as_is": (P074, {}),                          # proof: must give the committed record
    "074_target10": (P074, {"run_depth": None}),      # the literal standard; also checks emulate.py
}


def make(variant, out):
    plan, targets = VARIANTS[variant]
    cfg = json.loads(plan.with_name(plan.stem + "_config.json").read_text())
    for c in cfg["strategies"]["regimes"]["trending"]["components"]:
        if c["id"] in targets:
            p = c["transforms"][0]["params"]
            assert c["transforms"][0]["op"] == "standardise"
            if targets[c["id"]] is None:
                p.pop("target", None)
            else:
                p["target"] = targets[c["id"]]
    d = out / variant / "plans"
    d.mkdir(parents=True, exist_ok=True)
    shutil.copy(plan, d / plan.name)
    (d / (plan.stem + "_config.json")).write_text(json.dumps(cfg, indent=2) + "\n")
    record = out / variant / plan.stem
    windows = json.loads(cr.WINDOWS.read_text())
    line = cr.backtest(d / plan.name, sys.executable, record, windows, cr.coins.portfolio_group())
    print(variant, line[:200], flush=True)
    print(variant, "chart rows", chart_files.write(record), flush=True)


if __name__ == "__main__":
    out = Path(sys.argv[1]).resolve()
    for v in sys.argv[2:]:
        make(v, out)
