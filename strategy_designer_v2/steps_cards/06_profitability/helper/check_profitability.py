"""Step 6: profitability check. Reads one backtest record and applies the rule (rule.yaml) to the book the backtest
traded, after the backtest's own costs. It calculates only: no trade is rebuilt, no cost is computed, nothing is
measured on the prices beyond holding the same coins. No model call.

  VENV_PYTHON check_profitability.py path/to/04_backtest/backtests/<record>
Option: --checks-dir (default: ../checks next to this folder).

Definitions (the same for every backtest):
- The days of the strategy's regime (common/regime.md, common/measures.md; A18, operator 2026-11-30): for each coin,
  the days of the record the coin is in the regime the idea names (its plan's `Regime:` line), whether the book holds
  a position or not. A day's regime is the record's columns (regime_trend, regime_agitation, written by step 4) at the
  day's last bar: read, never computed here (common/regime.md, the regime's contract). An idea that names no regime: every day. A day of the regime carries the return from
  its close to the next close (the position its close decided). Every measure below is read on those days only; with
  no regime named, every day, exactly as before.
- The book of one coin in one window: the backtest's value after each rebalance and its fees
  (`postRebalance_total_value`), read at the last bar of each UTC day. Its daily returns stay inside the window.
- The backtest's book: every coin together, equal weight: on each day of a window, the mean of the daily returns of
  the coins that have that day. Holding: the same, from the coins' closing prices.
- Sharpe: mean over standard deviation of all the daily returns of all windows, times sqrt(365).
- Calmar: the annualised return of all the daily returns chained in window order, divided by the deepest fall of
  that chained curve. No fall and a positive return passes.
- Informative measures (common/measures.md: computed and shown, in no rule; operator, 2026-11-22): the daily standard deviation (ddof 1) of all the daily returns, the one
  inside the Sharpe; the yearly return, the numerator of Calmar: the chained curve's end, compounded to one year.
- Mean daily return, on days in a position (operator, 2026-11-22; information only since A18, 2026-11-30: it scales
  with the size of the position): the mean of all the daily returns divided by the share of (coin, day) pairs in which
  the coin held a position (held into one of the day's bars, or traded on it).
- Two more informative measures (A18): the share of the coins' days that are days of the regime, and the number of
  separate periods of the regime (consecutive days of one coin in it, cut at the windows' edges).
- Leave one window out: the Sharpe without the days of one window (the same window number for every coin, so the
  same period); the lowest over all windows.
- Trades per day: the backtest's trades, without those closed on a window's last bar (a forced close), divided by
  the number of days of the regime its bars cover (the distinct UTC days of each coin and window), every coin and
  window together.
  Per day, not per bar (2026-11-18): the same value on daily bars, and a rule that means the same on any bar size.

Why this cannot leak: a day's regime is the record's, computed by step 4 from closes up to that bar's close; it only
selects which of the record's finished daily returns are read, the return that follows the day's close.
"""
import argparse, gzip, json, math, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from lib import write_atomic  # noqa: E402  (shared helpers, common/lib.py)
import regime as R  # noqa: E402  (the regime's names and the record's columns, common/regime.py)
import completeness  # noqa: E402  (is the record complete and up to date, common/completeness.py)

import numpy as np
import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
MEASURES = [  # (rule key, label, comparison)
    ("sharpe_min", "Sharpe", "above"),
    ("sharpe_vs_hold_min", "Sharpe minus holding's Sharpe", "above"),
    ("leave_one_window_out_sharpe_min", "Lowest Sharpe, one window left out", "above"),
    ("calmar_min", "Calmar", "above"),
    ("trade_frequency_min", "Trades per day", "at least"),
]


def sharpe(r):
    r = np.asarray(r, float)
    if len(r) < 2 or r.std(ddof=1) == 0:
        return 0.0
    return float(r.mean() / r.std(ddof=1) * math.sqrt(365))


def calmar_parts(r):
    """The yearly return of daily returns chained in order, their deepest fall, and Calmar (the one over the other):
    (yearly, fall, calmar). Read by step 6's rule and, window by window, by the portfolio's analysis
    (common/period.md)."""
    r = np.asarray(r, float)
    curve = np.cumprod(1 + r)
    years = len(r) / 365
    ann = curve[-1] ** (1 / years) - 1 if years > 0 and curve[-1] > 0 else -1.0
    fall = float(np.max(1 - curve / np.maximum.accumulate(np.concatenate([[1.0], curve]))[1:]))
    calmar = math.inf if fall == 0 and ann > 0 else (ann / fall if fall > 0 else 0.0)
    return float(ann), fall, calmar


def daily(series, ts, keep=None):
    """Daily returns from a per-bar series: its value at the last bar of each UTC day, returns between days. `keep`
    (by day, tz-naive): the days of the regime; a return is kept when the day before it (its start) is one."""
    s = pd.Series(series.to_numpy(float), index=pd.to_datetime(ts, utc=True))
    closes = s.groupby(s.index.normalize()).last()
    r = closes.pct_change()
    if keep is not None:
        start = keep.reindex(closes.index.tz_localize(None), fill_value=False).to_numpy()
        r = r[np.r_[False, start[:-1]]]
    return r.dropna()


def idea_regime(record):
    """The regime the idea names, from its plan's `Regime:` line (run.md links the plan); None when it names none."""
    run_md = record / "run.md"
    rel = next((l.split("`")[1] for l in run_md.read_text().splitlines() if l.startswith("- Plan: `")), None) \
        if run_md.exists() else None
    plan = (record / rel) if rel else None
    if not plan or not plan.exists():
        return None
    line = next((l for l in plan.read_text().splitlines() if l.startswith("Regime:")), "")
    return R.regime_name(line[len("Regime:"):].split("(")[0])


def load(record, regime=None):
    """Per window: the equal-weight daily returns of the book and of holding, on the days of the regime; and the
    trade, bar and day counts (days: the coin-days of the regime; all_days: every coin-day; periods: the regime's
    periods, cut at the windows' edges)."""
    book, hold, trades, bars, days, coins, on_days, all_days, periods = {}, {}, 0, 0, 0, [], 0, 0, 0
    for coin in sorted(p for p in record.iterdir() if p.is_dir()):
        wins = sorted(coin.glob("w*/bars.csv.gz"), key=lambda p: int(p.parent.name[1:]))
        if not wins:
            continue
        coins.append(coin.name)
        for f in wins:
            w = int(f.parent.name[1:])
            d = pd.read_csv(f, usecols=lambda c: c in ("timestamp", "close", "postRebalance_total_value",
                                                       "postRebalance_current_allocation") + tuple(R.COLUMNS.values()))
            inside = None
            if regime:   # the day's regime: the record's columns at the day's last bar
                d = R.with_columns(d, coin.name, record)
                t = pd.to_datetime(d["timestamp"], utc=True).dt.tz_localize(None).dt.normalize()
                inside = pd.Series(R.in_regime(d, regime).to_numpy(), index=t.to_numpy()).groupby(level=0).last()
            book.setdefault(w, []).append(daily(d["postRebalance_total_value"], d["timestamp"], inside).rename(coin.name))
            hold.setdefault(w, []).append(daily(d["close"], d["timestamp"], inside).rename(coin.name))
            bars += len(d)
            day = pd.to_datetime(d["timestamp"]).dt.normalize()
            uday = pd.Index(day.unique())
            mine = inside.reindex(pd.to_datetime(uday, utc=True).tz_localize(None), fill_value=False).to_numpy() \
                if regime else np.ones(len(uday), bool)
            all_days += len(uday)
            days += int(mine.sum())
            periods += int((mine & ~np.r_[False, mine[:-1]]).sum())
            a = d["postRebalance_current_allocation"].fillna(0).to_numpy(float)
            held = pd.Series(np.r_[0.0, a[:-1]] != 0) | pd.Series(np.r_[a[0] != 0, a[1:] != a[:-1]])   # held into the bar, or traded on it
            on = held.groupby(day.to_numpy()).any().reindex(uday.to_numpy())
            on_days += int((on.to_numpy() & mine).sum())
            last = pd.to_datetime(d["timestamp"].iloc[-1])
            with gzip.open(f.parent / "trades.json.gz", "rt") as g:
                t = json.load(g)
            trades += sum(1 for x in t if pd.to_datetime(x["exit_time"]) != last)   # a close on the last bar is forced
    # each day's mean over the coins that have a return that day: the coins' returns stacked, then grouped by day (not
    # joined side by side: pandas 3.0.5 loses days when it joins indexes carrying a daily frequency; REPLAY_FOLLOWUP)
    eq = lambda parts: {w: x for w, v in parts.items() if len(x := pd.concat(v).groupby(level=0).mean().dropna())}
    return eq(book), eq(hold), trades, bars, days, coins, on_days, all_days, periods


def judge(book, hold, trades, days, rule):
    """The rule's five measures, each with its value, bar and passed or not: one definition for a backtest's book
    (check) and for a portfolio taken as one book (the card, "On a portfolio"; the final test's report). `book`, `hold`:
    {window: daily returns}, holding keyed by the same windows; `trades`: the trades, forced closes not counted; `days`:
    the coin-days they are counted over. Returns the rows, the book's and holding's returns chained in window order, the
    Sharpe with each window left out."""
    windows = sorted(book)
    r = np.concatenate([book[w].to_numpy() for w in windows])
    h = np.concatenate([hold[w].to_numpy() for w in windows])
    _, _, calmar = calmar_parts(r)
    loo = {w: sharpe(np.concatenate([book[x].to_numpy() for x in windows if x != w] or [np.empty(0)])) for w in windows}
    v = {
        "sharpe_min": sharpe(r),
        "sharpe_vs_hold_min": sharpe(r) - sharpe(h),
        "leave_one_window_out_sharpe_min": min(loo.values()),
        "calmar_min": calmar,
        "trade_frequency_min": trades / days if days else 0.0,
    }
    rows = []
    for key, label, cmp in MEASURES:
        ok = v[key] > rule[key] if cmp == "above" else v[key] >= rule[key]
        rows.append({"measure": key, "label": label, "value": v[key], "threshold": rule[key], "comparison": cmp, "passed": bool(ok)})
    return rows, r, h, loo


def check(record, rule, regime=None):
    book, hold, trades, bars, days, coins, on_days, all_days, periods = load(record, regime)
    share_on = on_days / days if days else 0.0          # the share of (coin, day) pairs in a position
    rows, r, h, loo = judge(book, hold, trades, days, rule)
    windows = sorted(book)
    years = len(r) / 365
    ann, fall, calmar = calmar_parts(r)
    facts = {"coins": coins, "windows": len(windows), "days": int(len(r)), "years": round(years, 2), "bars": bars,
             "trades": trades, "holding_sharpe": sharpe(h), "annualised_return": float(ann), "deepest_fall": fall,
             "worst_window_left_out": f"w{min(loo, key=loo.get)}",
             "daily_standard_deviation": float(r.std(ddof=1)) if len(r) > 1 else 0.0, "share_of_days_in_a_position": share_on,
             "mean_daily_return_on_days_in_a_position": float(r.mean()) / share_on if share_on > 0 else 0.0,
             "regime": regime, "share_of_days_of_the_regime": days / all_days if all_days else 0.0,
             "regime_periods": periods}
    return rows, facts


def fmt(x):
    if isinstance(x, float):
        return "inf" if math.isinf(x) else f"{x:.4g}"
    return str(x)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("record", type=Path, help="one backtest record folder")
    a.add_argument("--checks-dir", type=Path, default=HERE.parent / "checks")
    args = a.parse_args()

    record = args.record.resolve()
    rid = record.name
    rule = yaml.safe_load((HERE / "rule.yaml").read_text())
    out_dir = args.checks_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    index_path = out_dir / "INDEX.md"

    def index_line(line):
        lines = [l for l in (index_path.read_text().splitlines() if index_path.exists() else []) if not l.startswith(rid + ":")]
        write_atomic(index_path, "".join(l + "\n" for l in sorted(lines + [line])))

    if not list(record.glob("*/w*/bars.csv.gz")):
        index_line(f"{rid}: not checked: the record holds no window that ran")
        print(f"{rid}: not checked (no window ran)")
        return
    if why := completeness.why_not(record, completeness.local(record)):        # no answer on a record with a hole (common/completeness.py)
        index_line(f"{rid}: not checked: the backtest is {why}")
        print(f"{rid}: not checked (the backtest is {why})")
        return
    data = next((l[len("- Data: "):] for l in (record / "run.md").read_text().splitlines() if l.startswith("- Data: ")), "") \
        if (record / "run.md").exists() else ""

    regime = idea_regime(record)
    rows, facts = check(record, rule, regime)
    ok = all(x["passed"] for x in rows)
    decided = "every measure passed" if ok else "failed: " + "; ".join(x["label"] for x in rows if not x["passed"])
    status = "profitable enough" if ok else "not profitable enough"
    d = out_dir / rid
    d.mkdir(parents=True, exist_ok=True)
    informative = {"daily_standard_deviation": facts["daily_standard_deviation"], "yearly_return": facts["annualised_return"],
             "years": facts["years"], "share_of_days_in_a_position": facts["share_of_days_in_a_position"],
             "mean_daily_return_on_days_in_a_position": facts["mean_daily_return_on_days_in_a_position"],
             "regime": regime or "none named: every day",
             "share_of_days_of_the_regime": facts["share_of_days_of_the_regime"], "regime_periods": facts["regime_periods"]}
    write_atomic(d / "result.json", json.dumps({"status": status, "measures": rows, "decided_by": decided, "informative": informative},
                                               indent=2, default=str) + "\n")
    lines = ["---", f"backtest: {rid}", f"data: {data}", f"regime: {informative['regime']}", f"status: {status}", "---",
             "| Measure | Value | Rule | Passed |", "|---|---|---|---|"]
    lines += [f"| {x['label']} | {fmt(x['value'])} | {x['comparison']} {fmt(x['threshold'])} | {'yes' if x['passed'] else 'no'} |" for x in rows]
    lines += ["", "| Informative measure | Value |", "|---|---|",
              f"| Daily standard deviation | {100 * informative['daily_standard_deviation']:.3f} % |",
              f"| Yearly return | {100 * informative['yearly_return']:+.1f} % (over {informative['years']} years) |",
              f"| Days in a position | {100 * informative['share_of_days_in_a_position']:.0f} % of the days of the regime |",
              f"| Mean daily return, on days in a position | {1e4 * informative['mean_daily_return_on_days_in_a_position']:.2f} bps |",
              f"| Days of the regime | {100 * informative['share_of_days_of_the_regime']:.0f} % of the coins' days |",
              f"| Periods of the regime | {informative['regime_periods']} |"]
    lines += ["", f"- Decided by: {decided}",
              f"Record: `steps_cards/{os.path.relpath(record, STEPS)}`", "Rule: `steps_cards/06_profitability/helper/rule.yaml`"]
    write_atomic(d / "check.md", "\n".join(lines) + "\n")
    summary = "; ".join(f"{x['label']} {fmt(x['value'])}" for x in rows[:2] + rows[3:4])
    index_line(f"{rid}: {status} [{summary}]")
    print(f"{rid}: {status} ({decided})")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
