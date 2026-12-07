"""F4 live backtest (runs/F4_LIVE_BACKTEST_RUN.md): portfolio v8, unchanged, on the two coin lists chosen by topic 69's
ranking, at the real account, after rounding to Kraken units and after fees; v8 on its own 25 coins as the reference.

  VENV_PYTHON -I live_backtest.py records --python VENV_PYTHON   step 4 for v8's 15 strategies on the new coins
  VENV_PYTHON -I live_backtest.py measure                         coin_days_new_coins.csv.gz, then results.json

`records`: each v8 strategy, its plan unchanged (found by step 9's `common_record.find_plan`), on the coins with no
record, by step 9's own runner (`common_record.backtest`: the windows of research_2016.json, the 90-day rule, the
plan's warm-up, the hole rule), then step 4's chart files. Written in `records/<run>/<id>/` here (git ignores it).
`measure`: every strategy's coin-days (the common records for the portfolio coins, the final test's records for UNI,
XLM, SOL, the new records for the new coins), the new coins' ones written compressed in `coin_days_new_coins.csv.gz` (committed), then the
portfolio of each list:
- rule-5 weights; each coin's combined return (rule 6); the coins averaged day by day;
- the sizing factors measured on the list (`combine/helper/sizing.py`, `factors`; a coin's factor on its own record);
- the coin's money = account / coins run; units = round(allocation x money / unit), unit = Kraken step x previous
  close (rounding.py's rule); the return scaled by rounded / unrounded allocation (0 when rounded to 0);
- costs: the records carry the engine's (fee 5 bps + slippage per coin, cost_model.json), added back from each bar's
  change of position (gross); the rounded trades then pay the fee (and the slippage, in the last column) on the
  rounded size.
Why this cannot leak: the strategies, weights and sizing rule are fixed before the run (v8 and sizing.md); each bar's
decision is the engine's, on data to that bar's close; the factors read volatilities and a worst fall of the records,
never choose a strategy or a coin by its result; the unit is the step times the previous close.
"""
import argparse, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
DATA = REPO / "trading-bot" / "local_data"
for p in ("orchestration/combine/helper", "orchestration/common_record/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import combine as cb  # noqa: E402
import sizing as sz  # noqa: E402

FINAL = "final_XLM-SOL-DASH-UNI-LINK-FET-SHIB"
LISTS = {
    "A": {"account": 100, "coins": ["UNI", "FIL", "ALICE", "XLM", "ICP", "TRX", "ADA", "ARB", "INJ", "CFX", "SOL", "BAT"]},
    "B": {"account": 500, "coins": ["UNI", "QNT", "BCH", "ALICE", "XLM", "FIL", "AAVE", "ICP", "TRX", "NEAR", "XRP", "ARB", "CFX"]},
}
FINAL_COINS = ["UNI", "XLM", "SOL"]                       # reused from the final test's records
NEW = ["ALICE", "ICP", "ARB", "BAT", "QNT"]               # run here (CFX: no history, see the run file)
NOT_RUN = {"CFX": "Kraken's spot history starts 2026-02-06 (237 days to the archive's end): no window has its first "
                  "90 days and the shortest warm-up (121 days) before it"}
FEE = 5.0                                                 # bps, Kraken Futures taker (cost_model.json, kraken futures)
COST = json.loads((REPO / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
ROWS = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
WEIGHTS = {b["key"]: b["weight"] for b in v8["books"]}


def records(python):
    import common_record as cr
    import subprocess
    windows = json.loads(cr.WINDOWS.read_text(encoding="utf-8"))
    for k in WEIGHTS:
        r = ROWS[k]
        dest = HERE / "records" / r["run"] / r["id"]
        if cr.ran(dest) and (dest / "chart_bars.csv.gz").exists():
            print(f"{k}: exists", flush=True)
            continue
        if not k.endswith("_1d") and not all((DATA / f"kraken_{c}USD_4h.csv").exists() for c in NEW):
            print(f"{k}: hour-level files not ready, left for a later call", flush=True)
            continue
        plan, _, _ = cr.find_plan(r["run"], r["id"])
        print(cr.backtest(plan, python, dest, windows, NEW), flush=True)
        subprocess.run([python, str(STEPS / "04_backtest/helper/chart_files.py"), str(dest)], check=True)


def slip(coin):
    return COST["slippage_bps"].get(f"{coin}USD", COST["slippage_bps"]["default"])


def book_days(record, coins):
    """A record's coin-days on `coins`: the return from the previous close (net of the engine's costs), the position at
    the previous close, the position changes summed over the day's bars (turnover)."""
    f = record / "chart_bars.csv.gz"
    if not f.exists():
        return None
    b = pd.read_csv(f, usecols=["coin", "window", "timestamp", "close", "position", "value"])
    b = b[b.coin.isin([c + "USD" for c in coins])]
    if b.empty:
        return None
    b["position"] = b.position.fillna(0.0)
    b = b.sort_values(["coin", "window", "timestamp"])
    g = b.groupby(["coin", "window"])
    # traded = the change of position beyond the price's own drift of the held quantity (checked against the engine's
    # costs on three books: within 1.3 % of the cost it charged; the raw change overstates it by up to 26 % on 1h books)
    drift = g.position.shift(1) * (1 + g.close.pct_change()) / (1 + g.value.pct_change())
    b["turn"] = (b.position - drift).abs().fillna(b.position.abs())
    b["day"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    d = b.groupby(["coin", "window", "day"], as_index=False).agg(position=("position", "last"), value=("value", "last"),
                                                                 turn=("turn", "sum"))
    g = d.groupby(["coin", "window"])
    d["ret"] = g.value.pct_change()
    d["prev_pos"] = g.position.shift(1)
    d = d.dropna(subset=["ret"]).drop_duplicates(["day", "coin"])
    return d[["day", "coin", "window", "ret", "prev_pos", "turn"]]


def coin_days():
    portfolio = sorted({c for L in LISTS.values() for c in L["coins"]} | {c[:-3] for c in sz_coins()} - set(FINAL_COINS)
                       - set(NEW) - set(NOT_RUN))
    parts = []
    for k in WEIGHTS:
        r = ROWS[k]
        for src, rec, coins in (("common", STEPS / "04_backtest" / r["run"] / "common/backtests" / r["id"], portfolio),
                                ("final", STEPS / "04_backtest" / r["run"] / FINAL / "backtests" / r["id"], FINAL_COINS),
                                ("new", HERE / "records" / r["run"] / r["id"], NEW)):
            d = book_days(rec, coins)
            if d is not None:
                parts.append(d.assign(book=k, source=src))
    out = pd.concat(parts, ignore_index=True)
    # committed: the new coins' coin-days only (their records are not; the others are read from committed records)
    out[out.source == "new"].to_csv(HERE / "coin_days_new_coins.csv.gz", index=False, float_format="%.8g")
    return out


def sz_coins():
    return json.loads((STEPS / "orchestration/combine/portfolios/v8/sizing.json").read_text())["coin_factor"].keys()


def steps_table():
    live = {r["coin"]: r["step"] for r in json.loads((STEPS / "runs/f4_coin_choice/live_history.json").read_text())["coins"]}
    other = pd.read_csv(HERE / "steps_from_f4_coin_ranking.csv").set_index("coin").step.to_dict()
    return {c: (live[c], "live_history.json") if c in live else (other[c], "f4_coin_ranking inputs.csv") for c in
            set(live) | set(other)}


def prev_close(coins):
    out = {}
    for c in coins:
        d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"])
        d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        out[c] = d.drop_duplicates("day").set_index("day").close.sort_index().shift(1)
    return out


def measures(day):
    day = day.fillna(0.0)
    eq = (1 + day).cumprod()
    yearly = eq.iloc[-1] ** (365 / len(day)) - 1
    return {"days": int(len(day)), "sharpe": round(float(day.mean() / day.std() * math.sqrt(365)), 2),
            "yearly": round(float(yearly), 4), "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4)}


def portfolio(cd, coins, account, steps, closes):
    """The list's portfolio in every column, and per coin."""
    cd = cd[cd.coin.isin([c + "USD" for c in coins])].copy()
    R = cd.pivot_table(index=["day", "coin"], columns="book", values="ret")
    P = cd.pivot_table(index=["day", "coin"], columns="book", values="prev_pos").reindex(R.index).fillna(0)
    T = cd.pivot_table(index=["day", "coin"], columns="book", values="turn").reindex(R.index).fillna(0)
    w = pd.Series(WEIGHTS)[R.columns]
    f = sz.factors(R, P, w)
    coin = R.index.get_level_values("coin")
    cost = np.array([(FEE + slip(c[:-3])) / 1e4 for c in coin])
    slip_only = np.array([slip(c[:-3]) / 1e4 for c in coin])
    m = pd.Series(f["coin_factor"]).reindex(coin).to_numpy() * f["correlation_factor"] * f["max_drawdown_factor"]
    have = R.notna()
    net = (R * w).sum(axis=1, min_count=1)
    turn = (T * w).where(have).sum(axis=1)
    gross = net + turn * cost
    alloc = (P * w).where(have).sum(axis=1) * m
    gross, net, turn = gross * m, net * m, turn * m
    money = account / len(coins)
    unit = pd.Series([closes[c[:-3]].get(d, np.nan) * steps[c[:-3]][0] for d, c in R.index], index=R.index)
    units = np.round(alloc * money / unit)
    held = alloc.abs() > 1e-12
    ratio = ((units * unit / money) / alloc.where(held)).fillna(0)
    cols = {"recorded (engine fee + slippage, unrounded)": net,
            "1 no rounding, no costs": gross,
            "2 rounded, no costs": gross * ratio,
            "3 rounded + fee 0.05 %": gross * ratio - turn * ratio.abs() * FEE / 1e4,
            "4 rounded + fee + engine slippage": gross * ratio - turn * ratio.abs() * cost}
    res = {"coins_run": len(coins), "money_per_coin": round(money, 2), "factors": f,
           "share_held_coin_days_rounded_to_0": round(float((units[held] == 0).mean()), 3),
           "share_of_gross_return_on_days_flat_at_the_previous_close": round(float(gross[~held].sum() / gross.sum()), 3),
           "columns": {}, "per_year": {},
           "coins": {}}
    days = {}
    for name, r in cols.items():
        day = r.dropna().groupby(level="day").mean()
        days[name] = day
        res["columns"][name] = measures(day)
    yr = days["4 rounded + fee + engine slippage"]
    for name in ("1 no rounding, no costs", "4 rounded + fee + engine slippage"):
        res["per_year"][name] = {str(y): measures(s)["sharpe"] for y, s in days[name].groupby(days[name].index.year)}
    for c in sorted(set(coin)):
        sel = coin == c
        g, r4 = gross[sel].dropna(), cols["4 rounded + fee + engine slippage"][sel].dropna()
        u = units[sel][held[sel]].abs()
        sh = lambda s: round(float(s.mean() / s.std() * math.sqrt(365)), 2) if s.std() > 0 else None
        res["coins"][c[:-3]] = {"coin_days": int(sel.sum()), "sharpe_gross": sh(g), "sharpe_rounded_fees_slippage": sh(r4),
                                "coin_factor": f["coin_factor"][c], "units_normal_position": float(u.median()) if len(u) else None,
                                "held_days_rounded_to_0": round(float((u == 0).mean()), 3) if len(u) else None,
                                "drift_from_unrounded": round(float((ratio[sel][held[sel]] - 1).abs().median()), 3) if held[sel].any() else None,
                                "step": steps[c[:-3]][0], "step_from": steps[c[:-3]][1], "slippage_bps": slip(c[:-3])}
    return res, yr


def measure():
    cd = coin_days()
    steps = steps_table()
    v8coins = [c[:-3] for c in sz_coins()]
    all_coins = sorted({c for L in LISTS.values() for c in L["coins"]} | set(v8coins))
    closes = prev_close([c for c in all_coins if c not in NOT_RUN])
    out = {"lists": {}, "not_run": NOT_RUN, "coverage": {}}
    for c in all_coins:
        if c in NOT_RUN:
            continue
        x = cd[cd.coin == c + "USD"]
        out["coverage"][c] = {"strategies": int(x.book.nunique()), "coin_windows": int(x.groupby("book").window.nunique().sum()),
                              "source": ",".join(sorted(x.source.unique()))}
    runs = [(f"List {n}", [c for c in L["coins"] if c not in NOT_RUN], L["account"]) for n, L in LISTS.items()]
    runs += [("v8, 25 coins, at 100 USD", v8coins, 100), ("v8, 25 coins, at 500 USD", v8coins, 500)]
    for name, coins, acct in runs:
        res, _ = portfolio(cd, coins, acct, steps, closes)
        res["account"] = acct
        out["lists"][name] = res
        print(name, json.dumps(res["columns"]), flush=True)
    (HERE / "results.json").write_text(json.dumps(out, indent=1, default=float) + "\n")


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("what", choices=["records", "measure"])
    a.add_argument("--python")
    args = a.parse_args()
    records(args.python) if args.what == "records" else measure()
