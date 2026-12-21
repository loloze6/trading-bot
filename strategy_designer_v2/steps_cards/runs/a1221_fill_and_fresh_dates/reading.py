"""The reading of the fresh-dates rerun (A1221_FILL_AND_FRESH_DATES_RUN.md, section 3): per version, the whole
portfolio (its days.csv) and each bar size's part (the same charts and weights as the forward record, only that bar
size's strategies, at their own weights: what the part added to the portfolio's day), by the forward record's own
functions; and a check against the first run (daily strategies only): its days recomputed from the new charts.

  VENV_PYTHON runs/a1221_fill_and_fresh_dates/reading.py [--name fresh_dates_2026-09-01_filled]
"""
import argparse, csv, json, sys
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "forward_record" / "helper")); sys.path.insert(0, str(STEPS / "common"))
import forward_record as fr  # noqa: E402
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import update as up  # noqa: E402

FIRST = STEPS / "orchestration" / "combine" / "final_tests" / "fresh_dates_2026-09-01"


def row(label, r, weight=None):
    """One table line from daily returns r: days, return, Sharpe, worst fall, and the yearly return at a 20 % worst
    fall (`update.at_fall`, the project's measure: the scale found on the daily returns, then compounded)."""
    s = fr.stats(r)
    af = up.at_fall(pd.Series([float(x) for x in r], dtype=float))
    p = lambda x: "-" if x is None else f"{100 * x:+.2f} %"
    sh = "-" if s["sharpe"] is None else f"{s['sharpe']:.2f}"
    w = "" if weight is None else f" | {weight:.3f}"
    return (f"| {label}{w} | {s['days']} | {p(s['return'])} | {sh} | {p(s['worst_fall'] and -s['worst_fall'])} | "
            f"{p(af and af['yearly'])} |")


def main():
    a = argparse.ArgumentParser(); a.add_argument("--name", default="fresh_dates_2026-09-01_filled")
    a.add_argument("--versions", nargs="+", default=["v27", "v24"]); args = a.parse_args()
    out = FIRST.parent / args.name
    for v in args.versions:
        frozen = json.loads((out / v / "frozen.json").read_text())
        rows = fr.read_days(out / v / "days.csv")
        start, last = frozen["start_day"], rows[-1]["day"]
        print(f"## {v}: {len(frozen['books'])} strategies, {rows[0]['day']} to {last}\n")
        print("| Part | Weight | Days | Return | Sharpe | Worst fall | Yearly at a 20 % fall |\n|---|---|---|---|---|---|---|")
        print(row("whole portfolio", [r["portfolio"] for r in rows], sum(b["weight"] for b in frozen["books"])))
        charts, bar = {}, {}
        for b in frozen["books"]:
            charts[b["key"]] = fr.engine_dir(b, v, STEPS / "04_backtest" / args.name / v) / "chart_bars.csv.gz"
            bar[b["key"]] = fr.bar_of(STEPS / b["plan"])
        weights = {b["key"]: b["weight"] for b in frozen["books"]}
        end = pd.Timestamp(last) + pd.DateOffset(days=1)
        for size in ("1d", "4h", "1h"):
            keys = [k for k in charts if bar[k] == size and charts[k].exists()]
            if not keys:
                continue
            d = fr.keep_forward(fr.portfolio_and_holding(weights, {k: charts[k] for k in keys}), start)
            d = d[d.index < end]
            print(row(f"{size} part ({len(keys)})", d.portfolio.tolist(), sum(weights[k] for k in keys)))
        print(row("holding the coins | -", [r["holding"] for r in rows]))
        first = fr.read_days(FIRST / v / "days.csv")
        if first and any(bar[k] == "1d" and charts[k].exists() for k in charts):
            keys = [k for k in charts if bar[k] == "1d" and charts[k].exists()]
            d = fr.keep_forward(fr.portfolio_and_holding(weights, {k: charts[k] for k in keys}), start)
            same = diff = 0; worst = 0.0
            for r in first:
                t = pd.Timestamp(r["day"])
                if t in d.index:
                    e = abs(float(r["portfolio"]) - d.portfolio[t]); worst = max(worst, e)
                    same += e <= fr.SAME; diff += e > fr.SAME
            print(f"\nFirst run's {len(first)} days ({first[0]['day']} to {first[-1]['day']}), daily strategies only, "
                  f"recomputed from the new charts: {same} equal, {diff} different (largest gap {worst:.2e}).")
        # the same split on the first run's days only, and on the days after them
        cut = pd.Timestamp(first[-1]["day"]) if first else None
        if cut is not None:
            before = [r["portfolio"] for r in rows if pd.Timestamp(r["day"]) <= cut]
            after = [r["portfolio"] for r in rows if pd.Timestamp(r["day"]) > cut]
            hb = [r["holding"] for r in rows if pd.Timestamp(r["day"]) <= cut]
            ha = [r["holding"] for r in rows if pd.Timestamp(r["day"]) > cut]
            print(f"\n| Stretch | Days | Return | Sharpe | Worst fall | Yearly at a 20 % fall |\n|---|---|---|---|---|---|")
            print(row(f"portfolio to {cut.date()}", before))
            print(row(f"portfolio after {cut.date()}", after))
            print(row(f"holding to {cut.date()}", hb))
            print(row(f"holding after {cut.date()}", ha))
        print()


if __name__ == "__main__":
    main()
