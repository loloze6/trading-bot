"""Engine time (iteration 11): v8's daily books on 7 coins no step has used, to test on unseen coins what iteration 2
found on the judge part only (v8 earns less on coins thinly traded on Kraken).

The coins: COMP, ETC, OCEAN, SNX, STORJ, XTZ, YFI, the coins `common/coins.md` left out of the universe on 2026-11-26
for liquidity (14,000 to 82,000 USD a day, against 100,000). None is a final coin; none was ever backtested by a step.
Only daily files exist for them, so only v8's 11 daily books run (75 % of its weight); the comparison in iteration 11
is made on the daily books alone, for every coin.
Each book's plan, unchanged, by step 9's own runner (`common_record.backtest`: the research windows, the usable-window
rule of data_use.md section 3, the plan's warm-up), then step 4's chart files. Records go to `records/` here
(git-ignored), one folder per book.

Why this cannot leak: the engine decides each bar on data to that bar's close (the bot's own backtest); the plans are
fixed (v8's, unchanged); the coins were chosen by a rule fixed before tonight (coins.md's liquidity cut), not by any
result.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
REPO = STEPS.parents[1]
sys.path.insert(0, str(REPO / "live_preparation/coin_choice/helper"))
import backtest as bt  # noqa: E402
import common_record as cr  # noqa: E402

COINS = ["COMP", "ETC", "OCEAN", "SNX", "STORJ", "XTZ", "YFI"]
PY = Path("/home/user/venv/bin/python")
# iteration 16 (the designer's yes, 00:42): `engine_illiquid.py --coins A,B,... --records DIR` runs the same daily
# books on the 18 more venue coins, into their own records folder
if "--coins" in sys.argv:
    COINS = sys.argv[sys.argv.index("--coins") + 1].split(",")
RECS = HERE / (sys.argv[sys.argv.index("--records") + 1] if "--records" in sys.argv else "records")


def main():
    weights, rows = bt.version_books("v8")
    windows = json.loads(cr.WINDOWS.read_text(encoding="utf-8"))
    for k in weights:
        if k.endswith("_1d") == ("--non-daily" in sys.argv):   # 07:25: `--non-daily` runs v8's 4 hourly / 4-hour books instead
            continue
        r = rows[k]
        dest = RECS / r["run"] / r["id"]
        if (dest / "chart_bars.csv.gz").exists():
            continue
        plan = cr.find_plan(r["run"], r["id"])[0]
        print(k, flush=True)
        print(cr.backtest(plan, PY, dest, windows, COINS), flush=True)
        subprocess.run([str(PY), str(STEPS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True)


if __name__ == "__main__":
    main()
