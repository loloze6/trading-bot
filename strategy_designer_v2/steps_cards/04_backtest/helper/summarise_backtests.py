"""A one-table summary of a backtests folder, for the readings: per plan, the coins and windows run, the trades, and the
engine's forecast-against-next-return correlation (all bars) per window. It reads only metrics.json files (the engine's
figures); it reads no bars and judges nothing (that is step 5).

  VENV_PYTHON summarise_backtests.py BACKTESTS_DIR
"""
import glob, json, os, sys
from pathlib import Path


def main():
    root = Path(sys.argv[1])
    print("| plan | coin | windows | trades (sum) | forecast vs next return, all bars, per window |")
    print("|---|---|---|---|---|")
    import record_files as rf          # the per-period files, loose or packed (common/record_files.py)
    for plan in sorted(p for p in root.iterdir() if p.is_dir()):
        for coin in rf.coins(plan):
            ws = sorted(rf.glob(plan, f"{coin}/w*/metrics.json"), key=lambda p: int(p.parts[1][1:]))
            cores = [rf.read_json(plan, w)["core"] for w in ws]
            trades = sum(c.get("trade_count") or 0 for c in cores)
            corr = ", ".join(f"{c.get('forecast_return_corr_all_bars'):+.3f}" if isinstance(c.get("forecast_return_corr_all_bars"), (int, float)) else "n/a" for c in cores)
            print(f"| {plan.name} | {coin} | {len(ws)} | {trades} | {corr} |")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
