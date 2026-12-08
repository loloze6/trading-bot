"""The report of a portfolio run: what the bot did and earned, read from the run's own files (live_preparation/
05_mock_paper_trading.md, "The report"; reused by stage 6, 06_live.md, for its daily reading).

    python live/tools/run_report.py RUN_DIR [--expected EXPECTED_RANGE_JSON] [--out FILE]

Reads only the run folder (`live_runs/<name>/`): portfolio.json, each session's session.json, account.csv, coins.csv,
cap.csv, candles/, records/; the run's highest.json, stopped.json, proof.json when present. Writes RUN_DIR/report.md
(or --out). Changes nothing else. `--expected`: the expected range of a stretch of that length (stage 5's
expected_range.json), shown beside the result, for reading only.

The measures and their shared definitions (strategy_designer_v2/steps_cards/common/):
- The account's daily value: its total at the start, then at every 00:00 UTC, then at the run's last hour. Day d's
  return: the value at the next 00:00 over the value at d's 00:00 (the 00:00 total closes the day before, as P3 reads
  it). Return: the last value over the first, minus 1. Sharpe: the mean of the daily returns over their standard
  deviation, times the square root of 365 (measures.md). Worst fall: the deepest fall of the value below its highest
  so far (leverage.md, 5), on the daily values and on every hour (the hourly one is what the safety stop reads).
- Holding the same coins: each coin's mark (the close of the hour that ended at that time, from candles/) at the same
  times; each day the mean of the coins' returns (equal weight, rebalanced daily), chained (measures.md, "holding").
- Per coin, what the account earned there: the cash its fills moved (minus quantity x filled price, minus the fee),
  plus the position left at the last mark. The coins' sums add up to the account's change, exactly. Costs per coin:
  the fee, and the slippage (quantity x |filled price - the hour's close|).
- Per strategy, its contribution (contribution.md): weight x the coin's multiplier (size x coin scalar x correlation
  factor, 03_coin_scaling.md) x the record's daily return, over the number of coins (the account's slice, 02_slice.md),
  summed over its coins and days. They add up to the records' arithmetic (rule 6 with the file's sizing); the account
  differs from it by the rounding to the exchange's units, the netting of orders per coin, the cap, and the costs'
  difference: the gap is shown, not spread.
- Rounding: the coin-hours whose target was not zero but rounded to no position; the mean gap left in USD.
- Orders: their number, per coin; the cap (cap.csv: the hours it scaled the targets down, the smallest factor);
  leverage (the positions' value, long and short alike, over the account's total, every hour; leverage.md, 1); the
  safety stop (highest.json, stopped.json).
Modes: `backtest` and `mock` fill in coins.csv (price, fee); `live` in fills.csv (filled, price, fee); `paper` fills
nothing (its per-coin earnings and costs are then not shown).

Why this cannot leak: it reads a finished run's files after the fact; nothing the bot decides reads it.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import pandas as pd

HOUR = pd.Timedelta(hours=1)


# ---- reading ----------------------------------------------------------------------------------------------------
def _hours(path, cols=("hour",)):
    d = pd.read_csv(path)
    for c in cols:
        if c in d:
            d[c] = pd.to_datetime(d[c], format="ISO8601")
    return d


def sessions(run_dir):
    for s in sorted(Path(run_dir).glob("session_*")):
        if (s / "session.json").is_file() and (s / "account.csv").is_file():
            yield s, json.loads((s / "session.json").read_text(encoding="utf-8"))


def multipliers(portfolio):
    """Each coin's multiplier as live/portfolio.py's Portfolio.multiplier gives it (the same three numbers)."""
    size = float(portfolio.get("size", 1.0))
    cs = portfolio.get("coin_scaling")
    if not cs or not cs.get("on"):
        return {c: size for c in portfolio["coins"]}
    return {c: size * float(cs["coin_scalar"].get(c, cs.get("default_scalar", 1.0))) * float(cs["correlation_factor"])
            for c in portfolio["coins"]}


def marks(session_dir, coins):
    """coin -> Series of the hourly close indexed by the hour it ended (the mark the run used at that hour)."""
    out = {}
    for c in coins:
        f = Path(session_dir) / "candles" / f"{c}.csv"
        if f.exists():
            d = pd.read_csv(f, usecols=["timestamp", "close"])
            d["end"] = pd.to_datetime(d["timestamp"], format="ISO8601") + HOUR
            out[c] = d.drop_duplicates("end", keep="last").set_index("end")["close"].astype(float)
    return out


def fills(session_dir):
    """Every fill: hour, coin, qty (+ buy), price (filled), fee. Empty for paper."""
    s = Path(session_dir)
    c = _hours(s / "coins.csv", ("hour",)) if (s / "coins.csv").exists() else pd.DataFrame()
    if {"price", "fee", "order"} <= set(c.columns):                       # backtest, mock
        f = c[c["order"] != 0][["hour", "coin", "order", "price", "fee"]].rename(columns={"order": "qty"})
    elif (s / "fills.csv").exists():                                       # live
        f = _hours(s / "fills.csv", ("hour",))
        f = f[f["filled"].fillna(0) != 0][["hour", "coin", "filled", "price", "fee"]].rename(columns={"filled": "qty"})
    else:
        return pd.DataFrame(columns=["hour", "coin", "qty", "price", "fee"])
    return f.astype({"qty": float, "price": float, "fee": float})


def positions(session_dir):
    """coin-hours: hour, coin, target, position after the hour's order."""
    c = _hours(Path(session_dir) / "coins.csv", ("hour",))
    if "position_before" in c:
        c["after"] = (c["position_before"] + c["order"]).round(12)
    else:                                                                  # paper, live: the position read
        c["after"] = c["position"] + c["order"].where(c.get("sent", False) == True, 0.0)  # noqa: E712
    return c[["hour", "coin", "target", "after"]]


# ---- measures ----------------------------------------------------------------------------------------------------
def chain(r):
    eq = (1 + r).cumprod()
    return eq


def measures(values):
    """values: the account's value at each daily time (start, 00:00s, last hour)."""
    r = values.pct_change().dropna()
    sd = r.std()
    fall = float((1 - values / values.cummax()).max())
    return {"days": int(len(r)), "return": float(values.iloc[-1] / values.iloc[0] - 1),
            "sharpe": float(r.mean() / sd * math.sqrt(365)) if len(r) > 2 and sd > 0 else None,
            "worst_fall": fall, "daily": r}


def daily_times(acc, start_time, start_value):
    """The account's value at the start, every 00:00 and the last hour (a run's last row is the stop's)."""
    a = acc.drop_duplicates("hour", keep="last").set_index("hour")["total"].astype(float)
    pts = pd.concat([pd.Series({start_time: float(start_value)}), a[a.index.hour == 0]])
    if a.index[-1] not in pts.index:
        pts[a.index[-1]] = a.iloc[-1]
    return pts[~pts.index.duplicated(keep="last")].sort_index()


def holding(mk, times):
    rows = {}
    for c, m in mk.items():
        v = m.reindex(times)
        rows[c] = v.pct_change(fill_method=None)
    r = pd.DataFrame(rows).iloc[1:].mean(axis=1, skipna=True).fillna(0.0)
    eq = pd.concat([pd.Series([1.0], index=[times[0]]), chain(r)])
    return eq


def contributions(session_dir, portfolio, days):
    """(strategy, coin) -> daily contribution Series over `days` (each day's start time), contribution.md with the
    file's multiplier, over the number of coins; and per record its trades and coin-days held."""
    w = {Path(s["config"]).stem: float(s["weight"]) for s in portfolio["strategies"]}
    m, n = multipliers(portfolio), len(portfolio["coins"])
    out, info = {}, {}
    for rec in sorted((Path(session_dir) / "records").glob("*/*/record.csv")):
        name, coin = rec.parent.parent.name, rec.parent.name
        cols = ["timestamp", "postRebalance_total_value", "postRebalance_current_allocation",
                "succcess_execute_portfolio_rebalance"]
        d = pd.read_csv(rec, usecols=lambda c: c in cols).reindex(columns=cols)
        d["day"] = pd.to_datetime(d["timestamp"], format="ISO8601").dt.normalize()
        v = d.groupby("day")["postRebalance_total_value"].last()
        r = v.pct_change().reindex(days)
        out[(name, coin)] = (r * w[name] * m[coin] / n).fillna(0.0)
        inside = d[d["day"].isin(days)]
        info[(name, coin)] = {"trades": int((inside["succcess_execute_portfolio_rebalance"] == True).sum()),  # noqa: E712
                              "days_held": int((inside.groupby("day")["postRebalance_current_allocation"].last()
                                                .fillna(0).abs() > 1e-12).sum())}
    return out, info


# ---- the report -----------------------------------------------------------------------------------------------------
def pct(x, d=2):
    return "" if x is None or x != x else f"{x * 100:.{d}f} %"


def num(x, d=2):
    return "" if x is None or x != x else f"{x:,.{d}f}"


def build(run_dir, expected=None):
    run_dir = Path(run_dir)
    portfolio = json.loads((run_dir / "portfolio.json").read_text(encoding="utf-8"))
    coins = portfolio["coins"]
    ss = list(sessions(run_dir))
    if not ss:
        raise SystemExit(f"{run_dir}: no session with session.json and account.csv")
    first = ss[0][1]
    start_value = float(first["total_at_start"])
    start_time = pd.Timestamp(first.get("cutoff") or min(first.get("cutoffs", {}).values()))

    acc = pd.concat([_hours(s / "account.csv") for s, _ in ss]).sort_values("hour", kind="stable")
    values = daily_times(acc, start_time, start_value)
    hourly = pd.concat([pd.Series({start_time: start_value}),
                        acc.drop_duplicates("hour", keep="last").set_index("hour")["total"].astype(float)])
    hourly_fall = float((1 - hourly / hourly.cummax()).max())
    acc_m = measures(values)

    mk = {}
    for s, _ in ss:
        for c, m in marks(s, coins).items():
            mk[c] = m if c not in mk else pd.concat([mk[c], m[~m.index.isin(mk[c].index)]]).sort_index()
    hold_eq = holding(mk, values.index)
    hold_m = measures(hold_eq)

    # per coin: the account's own money
    f = pd.concat([fills(s) for s, _ in ss], ignore_index=True)
    pos = pd.concat([positions(s) for s, _ in ss], ignore_index=True)
    last = pos.sort_values("hour", kind="stable").groupby("coin").last()
    end_mark = {c: float(mk[c][mk[c].index <= pos["hour"].max()].iloc[-1]) for c in coins if c in mk}
    f["mark"] = [float(mk[c].get(h, float("nan"))) for c, h in zip(f["coin"], f["hour"])]
    f["slippage"] = f["qty"].abs() * (f["price"] - f["mark"]).abs()
    f["traded"] = f["qty"].abs() * f["price"]
    per_coin = {}
    for c in coins:
        g = f[f["coin"] == c]
        left = float(last["after"].get(c, 0.0)) * end_mark.get(c, 0.0)
        per_coin[c] = {"pnl": float(-(g["qty"] * g["price"]).sum() - g["fee"].sum() + left), "orders": int(len(g)),
                       "traded": float(g["traded"].sum()), "fee": float(g["fee"].sum()),
                       "slippage": float(g["slippage"].sum()), "left_open": left}
    filled = len(f) > 0

    # leverage, rounding
    pos["mark"] = [float(mk[c].get(h, float("nan"))) if c in mk else float("nan") for c, h in zip(pos["coin"], pos["hour"])]
    pos["value"] = pos["after"].abs() * pos["mark"]
    tot = acc.drop_duplicates("hour", keep="last").set_index("hour")["total"].astype(float)
    lev = (pos.groupby("hour")["value"].sum() / tot.reindex(pos.groupby("hour")["value"].sum().index))
    wanted = pos[pos["target"].abs() > 0]
    to_zero = wanted[wanted["after"] == 0]
    gap_usd = ((pos["target"] - pos["after"]).abs() * pos["mark"]).mean()

    cap = pd.concat([_hours(s / "cap.csv") for s, _ in ss if (s / "cap.csv").exists()]) if any(
        (s / "cap.csv").exists() for s, _ in ss) else pd.DataFrame(columns=["hour", "leverage_before", "factor"])
    stopped = json.loads((run_dir / "stopped.json").read_text()) if (run_dir / "stopped.json").exists() else None
    highest = json.loads((run_dir / "highest.json").read_text()) if (run_dir / "highest.json").exists() else None
    proof = json.loads((run_dir / "proof.json").read_text()) if (run_dir / "proof.json").exists() else None

    # per strategy (the records' arithmetic)
    days = list(values.index[:-1].normalize())
    contrib, rinfo = {}, {}
    for s, _ in ss:
        c, i = contributions(s, portfolio, pd.DatetimeIndex(days))
        for k, v in c.items():
            contrib[k] = contrib[k].add(v, fill_value=0.0) if k in contrib else v
        rinfo.update(i)
    per_strat = {}
    for (name, coin), v in contrib.items():
        x = per_strat.setdefault(name, {"contribution": 0.0, "coins": set(), "trades": 0, "days_held": 0})
        x["contribution"] += float(v.sum())
        x["trades"] += rinfo[(name, coin)]["trades"]
        x["days_held"] += rinfo[(name, coin)]["days_held"]
        if rinfo[(name, coin)]["trades"]:
            x["coins"].add(coin)
    rule6 = pd.concat(contrib.values(), axis=1).sum(axis=1) if contrib else pd.Series(dtype=float)

    # ---- writing ----
    mode = first.get("mode", "")
    total_end = float(values.iloc[-1])
    L = [f"# Run report: {run_dir.name}", "",
         f"Mode **{mode}**; portfolio {portfolio.get('research_version', '')}: {len(portfolio['strategies'])} strategies on "
         f"{len(coins)} coins; size {portfolio.get('size', 1)}, stop at a {pct(portfolio.get('stop_fall'), 0)} fall, "
         f"cap x{portfolio.get('max_leverage', '')}; commit `{str(first.get('commit', ''))[:11]}`.  ",
         f"Period: {values.index[0]} to {values.index[-1]} UTC ({acc_m['days']} days); sessions: {len(ss)}.  ",
         f"Written by `live/tools/run_report.py` from the run's files only.", "",
         "## The result, against holding the same coins", "",
         "| | The bot's account | Holding the coins (equal weight, same days) |", "|---|---|---|",
         f"| Start | {num(start_value)} USD | |",
         f"| End | {num(total_end)} USD | |",
         f"| Profit | **{num(total_end - start_value)} USD** | {num(start_value * hold_m['return'])} USD |",
         f"| Return | **{pct(acc_m['return'])}** | {pct(hold_m['return'])} |",
         f"| Sharpe (daily, x sqrt 365) | **{num(acc_m['sharpe'])}** | {num(hold_m['sharpe'])} |",
         f"| Worst fall (daily values) | **{pct(acc_m['worst_fall'])}** | {pct(hold_m['worst_fall'])} |",
         f"| Worst fall (every hour; what the stop reads) | {pct(hourly_fall)} | |",
         f"| Days up / down | {int((acc_m['daily'] > 0).sum())} / {int((acc_m['daily'] < 0).sum())} | "
         f"{int((hold_m['daily'] > 0).sum())} / {int((hold_m['daily'] < 0).sum())} |", ""]
    if expected:
        ex = json.loads(Path(expected).read_text(encoding="utf-8"))
        L += [f"## Against the expected range (for reading only)", "",
              f"Every stretch of {ex['days_per_stretch']} days in v8's records on these coins at this file's sizing and an "
              f"account of {num(ex['account'], 0)} USD (`{Path(expected).name}`). Where this run sits:", "",
              "| Column | Span | Return p10 / median / p90 | Sharpe p10 / median / p90 | Worst fall p10 / median / p90 | Stretches that lost |",
              "|---|---|---|---|---|---|"]
        for col in ("after measured costs", "after the engine's costs"):
            for span in ("all years", "from 2022"):
                s = ex["columns"][col][span]
                L.append(f"| {col} | {span} ({s['stretches']}) | {pct(s['return']['p10'], 1)} / {pct(s['return']['median'], 1)} / "
                         f"{pct(s['return']['p90'], 1)} | {num(s['sharpe']['p10'])} / {num(s['sharpe']['median'])} / "
                         f"{num(s['sharpe']['p90'])} | {pct(s['worst_fall']['p10'], 1)} / {pct(s['worst_fall']['median'], 1)} / "
                         f"{pct(s['worst_fall']['p90'], 1)} | {pct(s['share_negative'], 0)} |")
        L += [f"| **this run** | {acc_m['days']} days | **{pct(acc_m['return'], 1)}** | **{num(acc_m['sharpe'])}** | "
              f"**{pct(acc_m['worst_fall'], 1)}** | |", ""]
    if proof:
        p1 = proof.get("p1", [])
        L += ["## The proof (`proof.json`)", "",
              f"- P1, decisions ({proof.get('kind')}): **{sum(r['identical'] for r in p1)} of {len(p1)}** records identical"]
        if "p2_worst_gap_in_steps" in proof:
            L.append(f"- P2, positions: the largest gap left is {max(proof['p2_worst_gap_in_steps'].values()):.3f} of a step (pass: at most 0.5)")
        if "p3" in proof:
            b, a = proof["p3"]["before_costs"], proof["p3"]["after_costs"]
            t = proof.get("tolerance", {})
            L.append(f"- P3, return before costs: account {pct(b['cumulative']['account'], 3)} against rule 6 "
                     f"{pct(b['cumulative']['rule6'], 3)}; daily difference at most {pct(b['max_daily_difference'], 3)} "
                     f"(tolerance {pct(t.get('max_daily'), 3)} a day, {pct(t.get('max_cumulative'), 2)} in total); after "
                     f"costs: {pct(a['cumulative']['account'], 3)} against {pct(a['cumulative']['rule6'], 3)}")
            if "residual" in b:          # the proof subtracts the measured rounding (the operator, 2026-12-08)
                r = b["residual"]
                L.append(f"- P3, after the rounding to whole units ("
                         f"{'measured' if proof['p3'].get('rounding_measured') else 'not measured: no candles'}; at most "
                         f"{pct(proof['p3']['rounding']['max_daily'], 4)} a day): residual at most "
                         f"{pct(r['max_daily_difference'], 4)} a day, {pct(r['cumulative_difference'], 3)} in total "
                         "(what the tolerances check)")
        L += [f"- **{'PASS' if proof.get('pass') else 'FAIL'}**", ""]

    L += ["## Per coin: what the account earned there", ""]
    if filled:
        tot_fee = sum(x["fee"] for x in per_coin.values())
        tot_slip = sum(x["slippage"] for x in per_coin.values())
        L += [f"The coins' sums add up to the account's change: {num(sum(x['pnl'] for x in per_coin.values()), 4)} USD "
              f"against {num(total_end - start_value, 4)} USD.", "",
              "| Coin | Profit (USD) | Of the start | Orders | Traded (USD) | Fees (USD) | Slippage (USD) | Left open at the end (USD) |",
              "|---|---|---|---|---|---|---|---|"]
        for c in sorted(coins, key=lambda c: -per_coin[c]["pnl"]):
            x = per_coin[c]
            L.append(f"| {c} | {num(x['pnl'])} | {pct(x['pnl'] / start_value)} | {x['orders']} | {num(x['traded'], 0)} | "
                     f"{num(x['fee'])} | {num(x['slippage'])} | {num(x['left_open'])} |")
        L += [f"| **All** | **{num(sum(x['pnl'] for x in per_coin.values()))}** | "
              f"**{pct(sum(x['pnl'] for x in per_coin.values()) / start_value)}** | {sum(x['orders'] for x in per_coin.values())} | "
              f"{num(sum(x['traded'] for x in per_coin.values()), 0)} | {num(tot_fee)} | {num(tot_slip)} | |", "",
              "## Costs and rounding", "",
              f"- Fees: {num(tot_fee)} USD ({pct(tot_fee / start_value)} of the start); slippage: {num(tot_slip)} USD "
              f"({pct(tot_slip / start_value)}); together {pct((tot_fee + tot_slip) / start_value)}.",
              f"- Traded: {num(f['traded'].sum(), 0)} USD in {len(f)} orders over {f['hour'].nunique()} hours "
              f"({num(f['traded'].sum() / start_value / max(acc_m['days'], 1), 2)} x the start a day)."]
    else:
        L += ["No order was filled in this mode (paper): the per-coin earnings and costs are not shown.", "",
              "## Costs and rounding", ""]
    L += [f"- Rounding to the exchange's units: {len(to_zero)} of {len(wanted)} coin-hours with a target held no position "
          f"(the target smaller than half a step; {pct(len(to_zero) / max(len(wanted), 1), 1)}); the mean gap left "
          f"between target and position: {num(gap_usd, 2)} USD a coin-hour.", ""]

    L += ["## Per strategy: its contribution (the records' arithmetic)", "",
          "Each record's daily return x its weight x the coin's multiplier / the number of coins, summed "
          "(`common/contribution.md`). The account differs from their sum by the rounding, the netting of orders per "
          f"coin, the cap and the costs' difference: records' sum {pct(float(rule6.sum()), 2)}, the account's sum of "
          f"daily returns {pct(float(acc_m['daily'].sum()), 2)}, gap {pct(float(acc_m['daily'].sum() - rule6.sum()), 2)}.", "",
          "| Strategy | Weight | Contribution (points) | Coins traded | Trades | Coin-days held |", "|---|---|---|---|---|---|"]
    wts = {Path(s["config"]).stem: s["weight"] for s in portfolio["strategies"]}
    for name, x in sorted(per_strat.items(), key=lambda kv: -kv[1]["contribution"]):
        L.append(f"| {name[:70]} | {wts.get(name, '')} | {x['contribution'] * 100:+.2f} | {len(x['coins'])} | {x['trades']} | "
                 f"{x['days_held']} |")
    L.append("")

    L += ["## Orders, the cap and the stop", "",
          f"- Leverage (positions' value over the account, every hour): mean x{num(float(lev.mean()))}, highest "
          f"x{num(float(lev.max()))} at {lev.idxmax() if len(lev) else ''}.",
          f"- The cap (x{portfolio.get('max_leverage', '')}): " + (
              "never acted." if cap.empty else
              f"acted on {len(cap)} hours (`cap.csv`): targets scaled by x{num(float(cap['factor'].min()), 3)} at the "
              f"lowest; leverage before it at most x{num(float(cap['leverage_before'].max()))}."),
          "- The safety stop: " + (
              f"**tripped** at {stopped['hour']} (fall {pct(stopped['fall'])}; `stopped.json`)." if stopped else
              f"not tripped; highest value {num(highest['highest']) if highest else ''} USD; worst hourly fall "
              f"{pct(hourly_fall)} against the stop's {pct(portfolio.get('stop_fall'), 0)}."), ""]

    L += ["## The account, day by day", "",
          "| Day (UTC, value at its end) | Account (USD) | Day's return | Holding's day | Records' day (rule 6) |",
          "|---|---|---|---|---|"]
    hold_d = hold_eq.pct_change()
    for i in range(1, len(values)):
        t = values.index[i]
        d0 = values.index[i - 1].normalize()
        L.append(f"| {values.index[i - 1].date()} | {num(values.iloc[i])} | {pct(values.iloc[i] / values.iloc[i - 1] - 1)} | "
                 f"{pct(hold_d.get(t))} | {pct(rule6.get(d0))} |")
    L.append("")
    return "\n".join(L)


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("run_dir", type=Path)
    a.add_argument("--expected", type=Path)
    a.add_argument("--out", type=Path)
    x = a.parse_args(argv)
    text = build(x.run_dir, x.expected)
    out = x.out or x.run_dir / "report.md"
    out.write_text(text + "\n", encoding="utf-8")
    print(out)
    return out


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
