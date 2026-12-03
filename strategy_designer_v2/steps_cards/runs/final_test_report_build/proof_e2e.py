"""FINAL_TEST_REPORT_BUILD_RUN's proof: the whole final test (step 12), end to end, with the real engine, on three
portfolio coins standing in for the final group, written in a scratch folder; then a version whose plan cannot be found,
refused before the mark.

  VENV_PYTHON -I proof_e2e.py VENV_PYTHON SCRATCH_DIR OUT_DIR

SCRATCH_DIR is a stand-in for steps_cards/: links to the real plans, verdicts, step 4's helper and windows, the books'
common records (read only); its own register (a copy), its own portfolios/ (a hand-made version `vT` of four v8 books at
v8's weights, two of them paying_rerun_run books whose plans live in validation_run and night3_1h_run) and final_tests/.
Every file the final test writes lands there. OUT_DIR receives the small files the run's reading quotes. No final coin
(common/coins.py, FINAL) is read: the coins are BTC, ETH, LTC, passed as `coin_list`.
"""
import json, os, shutil, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import combine as cb, update as up, final_test as ft  # noqa: E402

PY, T, OUT = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
COINS = ["BTC", "ETH", "LTC"]
assert not set(COINS) & set(ft.coins.FINAL)
v8 = json.loads((cb.FUNC / "portfolios" / "v8" / "portfolio.json").read_text())
PICK = ("paying_rerun_run__001-01", "paying_rerun_run__018-05", "brief_absorption_run__030-03", "night9_fallcalmfade_run__074-01")
books = [b for b in v8["books"] if b["key"].startswith(PICK)]
assert len(books) == 4, [b["key"] for b in books]

if T.exists():
    shutil.rmtree(T)
for d in ("03_test_plan", "05_verification", "06_profitability", "common", "04_backtest/helper", "04_backtest/windows",
          "orchestration/common_record"):
    (T / d).parent.mkdir(parents=True, exist_ok=True)
    os.symlink(STEPS / d, T / d)
reg = json.loads((cb.REG / "books.json").read_text())
rows = {r["key"]: r for r in reg}
for b in books:
    r = rows[b["key"]]
    (T / "04_backtest" / r["run"]).mkdir(parents=True, exist_ok=True)
    for sub in ("common", "backtests"):                     # read only: the common record, the record config find_plan reads
        if (STEPS / "04_backtest" / r["run"] / sub).exists() and not (T / "04_backtest" / r["run"] / sub).exists():
            os.symlink(STEPS / "04_backtest" / r["run"] / sub, T / "04_backtest" / r["run"] / sub)
func = T / "orchestration" / "combine"
(func / "portfolios" / "vT").mkdir(parents=True)
(T / "register").mkdir()
(T / "register" / "books.json").write_text(json.dumps(reg))
(func / "portfolios" / "vT" / "portfolio.json").write_text(json.dumps({"version": "vT", "commit": "hand-made", "books": books}))
(func / "portfolios" / "vT" / "measures.json").write_text(json.dumps({"ready": True, "portfolio_coins": "hand-made: not measured"}))
(func / "portfolios" / "INDEX.md").write_text("# Portfolio versions\n\n" + "\n".join(up.HEADER)
                                              + "\n| vT | hand-made | 4 | 4 | - | - | ready | not made |\n")
cb.STEPS, cb.FUNC, cb.REG = T, func, T / "register"
up.PORTFOLIOS, ft.MARKS = func / "portfolios", func / "final_tests"

found, missing = ft.plans("vT")
assert not missing, missing
print("plans:", {k.split("__")[1][:12]: v[2] for k, v in found.items()}, flush=True)
assert ft.refusal("vT", COINS) is None
rec = ft.final_test("vT", PY, coin_list=COINS)

# a version whose plan cannot be found: refused before the mark
ghost = dict(rows[books[0]["key"]], run="nowhere_run", key="nowhere_run__" + rows[books[0]["key"]]["id"])
(T / "register" / "books.json").write_text(json.dumps(reg + [ghost]))
(func / "portfolios" / "vU").mkdir()
(func / "portfolios" / "vU" / "portfolio.json").write_text(json.dumps({"version": "vU", "books": books[1:] + [
    {"key": ghost["key"], "weight": 0.1}]}))
(func / "portfolios" / "vU" / "measures.json").write_text(json.dumps({"ready": True}))
ft.MARKS = func / "final_tests_vU"
why = ft.refusal("vU", COINS)
try:
    ft.final_test("vU", PY, coin_list=COINS)
    refused = None
except SystemExit as e:
    refused = str(e)
summary = {"group": rec["group"], "coins_with_bars": rec["coins_with_bars"], "plans": rec["plans"],
           "result": rec["result"], "workflow_bar": rec["workflow_bar"], "says": rec["says"], "decision": rec["decision"],
           "report": rec["report"], "files": sorted(str(p.relative_to(func)) for p in (func / "final_tests").rglob("*") if p.is_file()),
           "unfound_plan": {"refusal": why, "final_test": refused, "mark_written": ft.MARKS.exists()}}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "summary.json").write_text(json.dumps(summary, indent=1, default=str) + "\n")
shutil.copy(func / "final_tests" / rec["group"] / "report.md", OUT / "report.md")
shutil.copy(func / "final_tests" / rec["group"] / "analysis" / "analysis.md", OUT / "analysis.md")
print(json.dumps({k: summary[k] for k in ("workflow_bar", "unfound_plan", "files")}, indent=1))
