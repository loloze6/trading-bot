"""PINNED_PYTHON_BUILD, proof (b): a fixed run, `pinned_proof_run`, for one idea, written into a steps_cards folder.
The window bars of 035-01 (replay_night7_chopreversal_run) are not in git and this container has no price data, so its
step 6 cannot be rerun here; this run keeps 035-01's idea, brief, plan, config and verdict (the stored files, copied),
and gives it a hand-made record of the same shape as the one that showed the fault: two coins, three windows of 63
daily bars, the regime's days uneven between the coins (window 2: BTC 10 days, ETH 63 days, as 035-01's window 21).
Fixed seed: the same files every time. Its steps 3, 4 and 5 are stored, so run_idea skips them and runs step 6.
  python3 make_fixed_run.py STEPS_CARDS_DIR
Why this cannot leak: synthetic prices, no market data read."""
import gzip, json, shutil, sys
from pathlib import Path

import numpy as np
import pandas as pd

ST = Path(sys.argv[1]).resolve()
SRC, RUN = "replay_night7_chopreversal_run", "pinned_proof_run"
IDEA = "035-01_falling-agitated-scaled-fall-rebound"
RID = IDEA + "_1d"
ORIG = Path(__file__).resolve().parents[2]          # the stored files are read from this branch's steps_cards

for sub in ("03_test_plan/{}/plans", "05_verification/{}/verdicts", "04_backtest/{}/backtests", "06_profitability/{}/checks"):
    shutil.rmtree(ST / sub.format(RUN).split("/")[0] / RUN, ignore_errors=True)
plans = ST / "03_test_plan" / RUN / "plans"
plans.mkdir(parents=True)
for f in (f"{RID}.md", f"{RID}_config.json"):
    shutil.copy(ORIG / "03_test_plan" / SRC / "plans" / f, plans / f)
shutil.copytree(ORIG / "05_verification" / SRC / "verdicts" / RID, ST / "05_verification" / RUN / "verdicts" / RID)

rec = ST / "04_backtest" / RUN / "backtests" / RID
rng = np.random.default_rng(2026)
regime_days = {"BTCUSD": {1: range(20, 50), 2: range(30, 40), 3: range(0, 45)},
               "ETHUSD": {1: range(10, 63), 2: range(0, 63), 3: range(15, 63)}}
for coin, wins in regime_days.items():
    for k, inside_days in wins.items():
        d = rec / coin / f"w{k}"
        d.mkdir(parents=True)
        ts = pd.date_range(f"2021-{4 * k - 3:02d}-01", periods=63, freq="D")
        inside = np.isin(np.arange(63), list(inside_days))
        book = 1000 * np.cumprod(1 + 0.001 + rng.normal(0, 0.012, 63))
        close = 100 * np.cumprod(1 + rng.normal(0, 0.03, 63))
        pd.DataFrame({"timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"), "close": close, "postRebalance_total_value": book,
                      "postRebalance_current_allocation": 1.0,
                      "regime_trend": np.where(inside, "falling", "rising"),
                      "regime_agitation": np.where(inside, "agitated", "calm")}).to_csv(
            d / "bars.csv.gz", index=False, compression="gzip")
        with gzip.open(d / "trades.json.gz", "wt") as g:
            json.dump([{"exit_time": ts[i].isoformat()} for i in range(2, 60, 2)], g)
(rec / "run.md").write_text(f"# Backtest of {RID}\n\n- Plan: `../../../../03_test_plan/{RUN}/plans/{RID}.md`\n"
                            "- Config: `config.json` (a copy of the plan's config)\n"
                            "- Data: BTC, ETH as BTCUSD, ETHUSD (hand-made, PINNED_PYTHON_BUILD); 1d bars; windows w1 to w3\n")
shutil.copy(plans / f"{RID}_config.json", rec / "config.json")
print(f"{RUN}: plan, verdict and a hand-made record for {RID} written under {ST}")
