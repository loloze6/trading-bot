"""Session E, 2026-12-20, task 2's proof: one real record, as it is (loose) and packed (common/record_files.py), read
by every reader of a record's per-period files and by steps 5 and 6 (their helpers, as the common record calls them):
the same results. Works on copies in OUT; the repository's record is not changed.

  VENV_PYTHON pack_proof.py RUN RID OUT
"""
import json, shutil, subprocess, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
for p in ("common", "orchestration/common_record/helper", "orchestration/unseen_test/helper", "07_common/helper",
          "run_viewer/helper"):
    sys.path.insert(0, str(STEPS / p))
import record_files as rf, corrections, common_record as cr, unseen_test as ut, analyse, build_page  # noqa: E402
from lib import coin_days  # noqa: E402

run, rid, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
src = STEPS / "04_backtest" / run / "common" / "backtests" / rid
plan, measure, _ = cr.find_plan(run, rid)
measure = STEPS / "05_verification" / run / "common" / "verdicts" / rid / "measure.py"
PY = sys.executable


def readers(rec):
    files = corrections.Files()
    m = rf.first(rec, "*/w*/manifest.json")
    return {"common_record.ran": cr.ran(rec), "common_record.coverage": cr.coverage(rec),
            "unseen_test.coverage": ut.coverage(rec), "unseen_test.backtest_ran": ut.backtest_ran(rec),
            "corrections": corrections.record_corrections(rec, files),
            "similarity: the first manifest's git_sha": rf.read_json(rec, m)["git_sha"],
            "analyse.recorded_cost": analyse.recorded_cost(rec),
            "build_page.book_by_window": build_page.book_by_window(rec),
            "lib.coin_days (combine, the judge)": coin_days(rec).to_csv(index=False)}


def steps56(root):
    r = root / "backtests" / rid
    subprocess.run([PY, STEPS / "05_verification/helper/make_verdict.py", plan, "--python", PY, "--records-root",
                    root / "backtests", "--verdicts-dir", root / "verdicts", "--measure", measure], check=True,
                   capture_output=True)
    subprocess.run([PY, STEPS / "06_profitability/helper/check_profitability.py", r, "--checks-dir", root / "checks"],
                   check=True, capture_output=True)
    load = lambda f: {k: v for k, v in json.loads(f.read_text()).items() if k not in ("made_utc", "at", "seconds")}
    return {"step5": load(root / "verdicts" / rid / "result.json"), "step6": load(root / "checks" / rid / "result.json")}


res = {}
for kind in ("loose", "packed"):
    root = out / kind
    shutil.rmtree(root, ignore_errors=True)
    shutil.copytree(src, root / "backtests" / rid)
    if kind == "packed":
        print("packed", rf.pack(root / "backtests" / rid), "files")
    res[kind] = {**readers(root / "backtests" / rid), **steps56(root)}
same = {k: res["loose"][k] == res["packed"][k] for k in res["loose"]}
print(json.dumps(same, indent=1))
print("ALL THE SAME" if all(same.values()) else "DIFFERENT: " + ", ".join(k for k, v in same.items() if not v))
