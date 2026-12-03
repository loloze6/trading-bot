"""One-off (runs/NIGHT_MERGE_FIXES_RUN.md): one v8 book's common record rerun on the merged code, one coin (BTC), every
window, with common_record's own backtest(); its window table compared, row by row, with the committed run.md.

  VENV_PYTHON runs/night_merge_fixes/v8_rerun.py OUT_DIR
"""
import json, re, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "common_record" / "helper"))
import common_record as cr  # noqa: E402

RUN, ID, COIN = "night6_yearlow_run", "031-01.g1_weekly-gains-carry-into-saturday_1d", "BTC"
out = Path(sys.argv[1]) / ID
plan = STEPS / "03_test_plan" / RUN / "plans" / f"{ID}.md"
windows = json.loads(cr.WINDOWS.read_text())
windows = windows["windows"] if isinstance(windows, dict) else windows
print(cr.backtest(plan, sys.executable, out, windows, [COIN]))


def rows(text, sym):
    part = text.split(f"- {sym}:", 1)[1].split("\n- ", 1)[0]
    return re.findall(r"^\| (w\d+) \| (.*) \|$", part, re.M)


old = rows((STEPS / "04_backtest" / RUN / "common" / "backtests" / ID / "run.md").read_text(), f"{COIN}USD")
new = rows((out / "run.md").read_text(), f"{COIN}USD")
diff = [(a, b) for a, b in zip(old, new) if a != b]
print(f"{COIN}USD: committed {len(old)} windows, rerun {len(new)}; rows that differ: {len(diff) + abs(len(old) - len(new))}")
for a, b in diff:
    print("  committed", a, "\n  rerun    ", b)
