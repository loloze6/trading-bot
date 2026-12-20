"""Task 3 (iii) of session E: common/corrections.py's check on every named run, written to one JSON file (no
corrections.json is written in the runs): which tested ideas read rows the data files no longer hold today.

  VENV_PYTHON corrections_all_runs.py OUT.json
Reads files only."""
import json, sys, time
from pathlib import Path

STEPS = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(STEPS / "common"))
import corrections as C  # noqa: E402

files, out, t0 = C.Files(), {}, time.time()
runs = sorted({p.parent.name for p in STEPS.glob("05_verification/*_run/verdicts")})
n_ideas = n_windows = 0
for run in runs:
    found = {}
    for idea, rec in C.tested_ideas(run).items():
        n_ideas += 1
        n_windows += len(list(rec.glob("*/w*/manifest.json")))
        w = C.record_corrections(rec, files)
        if w:
            found[idea] = {"backtest": rec.name, "windows": [list(x) for x in w]}
    out[run] = found
summary = {"runs": len(runs), "tested_ideas": n_ideas, "windows": n_windows, "seconds": round(time.time() - t0),
           "ideas_with_corrected_data": sum(len(v) for v in out.values()),
           "windows_corrected": sum(len(x["windows"]) for v in out.values() for x in v.values())}
Path(sys.argv[1]).write_text(json.dumps({"summary": summary, "runs": out}, indent=1))
print(json.dumps(summary))
