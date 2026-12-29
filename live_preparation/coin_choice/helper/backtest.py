"""coin_choice, the backtest (card: ../../coin_choice.md): a portfolio version, unchanged, on a list of coins, at an
account, rounded to the venue's units, after the measured costs of trading them.

- Records: each of the version's strategies on each coin, its plan unchanged. Read where they exist: the common
  records (step 9, the portfolio coins), the final test's records (step 12, the final coins), this tool's records
  (`records/<run>/<id>/<label>/`, git-ignored, kept between runs). A coin with none is run here by step 9's own runner
  (`common_record.backtest`: the windows of research_2016.json, the usable-window rule of data_use.md section 3, the
  plan's warm-up), then step 4's chart files.
- The portfolio of a list: rule-5 weights; each coin's combined return (rule 6); the coins averaged day by day; the
  sizing factors measured on the list (`combine/helper/sizing.py`, `factors`), so the positions are the list's own.
- Units at an account (`units`): the coin's money = account / coins; units = round(allocation x money / unit), the unit
  = the venue's step x the previous close; the coin's return scaled by rounded / unrounded allocation (0 at 0 units).
- Costs (`charge`, fix 3): the records carry the engine's costs (the fee and a slippage per coin of
  trading-bot/config/cost_model.json, 18.2 bps for a coin it does not list); they are added back from each bar's
  traded share of the position (the change of position beyond the price's own drift), then each coin's measured cost
  is charged on the rounded trades: the venue's taker fee + half the book spread + the slippage at the order size
  (the ranking's order books; the smallest measured order size at or above the coin's normal position). Funding is not
  charged (the ranking counts it as a cost of choosing a coin; the backtest does not model it).
Pure functions (tested): traded, charge, units, order_size, measures.
Why this cannot leak: the strategies, weights and sizing rule are fixed before the run; each bar's decision is the
engine's, on data to that bar's close; the factors read volatilities and a worst fall of the records, never choose a
strategy or a coin by its result; the unit uses the previous close.
"""
import json, math, shutil, subprocess, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
STEPS = REPO / "strategy_designer_v2" / "steps_cards"
for p in ("orchestration/combine/helper", "orchestration/common_record/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import combine as cb  # noqa: E402
import sizing as sz  # noqa: E402
import coins as coin_rules  # noqa: E402
import completeness  # noqa: E402  (is a record complete and up to date: common/completeness.py)

DATA = coin_rules.DATA                                     # the price files of the run's series (common/coins.py)
JOINED = coin_rules.PRICE_SERIES != "spot"
RECORDS = HERE.parent / "records" / (coin_rules.PRICE_SERIES if JOINED else "")   # joined prices: records of their own

ENGINE = json.loads((REPO / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]
FINAL_TESTS = STEPS / "orchestration" / "combine" / "final_tests"   # one record per final test made (group, coins)


def final_groups():
    """[(group, its coins)] of every final test made (orchestration/combine/final_tests/<group>.json): a used final
    group's records stay a book's records after the group is redrawn (common/coins.md, the draw of 2026-12-18)."""
    return [(r["group"], set(r["coins"])) for r in
            (json.loads(f.read_text()) for f in sorted(FINAL_TESTS.glob("final_*.json")))]


# ---- pure parts -------------------------------------------------------------------------------------------------
def traded(position, previous, close_return, value_return):
    """Per bar: the share of the position traded = |position - the previous bar's position carried by the price| (the
    held quantity's allocation drifts with the price and the equity without any trade); a window's first bar: its
    whole position."""
    drift = previous * (1 + close_return) / (1 + value_return)
    return (position - drift).abs().fillna(position.abs())


def charge(gross, turnover, ratio, cost):
    """The return after a cost per unit traded: the gross return scaled by the rounding ratio, minus the rounded
    traded share times the cost (a share of the price)."""
    return gross * ratio - turnover * ratio.abs() * cost


def units(allocation, money, unit):
    """(units, ratio): whole units of an allocation (a share of the coin's money) and rounded / unrounded allocation
    (0 where nothing is held)."""
    u = np.round(allocation * money / unit)
    held = allocation.abs() > 1e-12
    ratio = ((u * unit / money) / allocation.where(held)).fillna(0)
    return u, ratio


def order_size(notional, sizes=(25, 250)):
    """The smallest measured order size at or above a typical order, else the largest."""
    return next((s for s in sizes if s >= notional), sizes[-1])


def measures(day):
    day = day.fillna(0.0)
    eq = (1 + day).cumprod()
    sd = day.std()
    return {"days": int(len(day)), "sharpe": round(float(day.mean() / sd * math.sqrt(365)), 2) if len(day) > 2 and sd > 0 else None,
            "yearly": round(float(eq.iloc[-1] ** (365 / len(day)) - 1), 4),
            "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4)}


# ---- records ------------------------------------------------------------------------------------------------------
def version_books(version):
    p = json.loads((cb.FUNC / "portfolios" / version / "portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    return {b["key"]: b["weight"] for b in p["books"]}, rows


def record_sources(row):
    """[(record folder, its coins)] for one book: common, final test, this tool's records. On the joined prices: this
    tool's records only (the others were made on spot's)."""
    if JOINED:
        return own_records(row)
    out = [(STEPS / "04_backtest" / row["run"] / "common/backtests" / row["id"], set(coin_rules.common_record_coins()))]
    # a past final test's record is a source only when it is complete: else this tool makes its own, the test's stays as it was
    out += [(d, cs) for g, cs in final_groups() if usable(d := STEPS / "04_backtest" / row["run"] / g / "backtests" / row["id"])]
    return out + own_records(row)


def usable(d):
    """A finished record, complete and up to date (common/completeness.py)."""
    return (d / "chart_bars.csv.gz").exists() and (d / completeness.FILE).exists() and not completeness.why_not(d)


def own_records(row):
    """This tool's finished records: `chart_bars.csv.gz` is the last file `run_records` writes, so a record cut by a stop
    (2026-12-23: the container restarted in the middle of one) is not one, and is made again. So is one that is
    incomplete, out of date or without its completeness file (2026-12-29)."""
    return [(d, {p.name[:-3] for p in d.iterdir() if p.is_dir() and p.name.endswith("USD")})
            for d in sorted((RECORDS / row["run"] / row["id"]).glob("*/")) if usable(d)]


def has_record(row, coin):
    """The book has a record on the coin: a source covering the coin holds its folder, loose or packed
    (common/record_files.py: in a clone a packed record's coins exist only in its pack)."""
    import record_files as rf
    return any(coin in cs and f"{coin}USD" in rf.coins(rec) for rec, cs in record_sources(row))


def run_records(version, coin_list, python):
    """Each strategy of the version on each coin of `coin_list` without a record (resumable)."""
    import common_record as cr
    weights, rows = version_books(version)
    windows = json.loads(cr.WINDOWS.read_text(encoding="utf-8"))
    for k in weights:
        r = rows[k]
        plan = None
        for c in coin_list:
            if has_record(r, c):
                continue
            dest = RECORDS / r["run"] / r["id"] / c
            if dest.exists():                                # cut before its last file: made again from nothing
                shutil.rmtree(dest)
            plan = plan or cr.find_plan(r["run"], r["id"])[0]
            print(cr.backtest(plan, python, dest, windows, [c]), flush=True)
            subprocess.run([str(python), str(STEPS / "04_backtest/helper/chart_files.py"), str(dest)], check=True,
                           capture_output=True)


def book_days(record, coins):
    """A record's coin-days on `coins`: the return from the previous close (net of the engine's costs), the position
    at the previous close, the share traded over the day's bars. An incomplete or out-of-date record is refused."""
    f = record / "chart_bars.csv.gz"
    if not f.exists():
        return None
    b = pd.read_csv(f, usecols=["coin", "window", "timestamp", "close", "position", "value"])
    completeness.require(record, set(b[["coin", "window"]].drop_duplicates().itertuples(index=False, name=None)))
    b = b[b.coin.isin([c + "USD" for c in coins])]
    if b.empty:
        return None
    b["position"] = b.position.fillna(0.0)
    b = b.sort_values(["coin", "window", "timestamp"])
    g = b.groupby(["coin", "window"])
    b["turn"] = traded(b.position, g.position.shift(1), g.close.pct_change(), g.value.pct_change())
    b["day"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    d = b.groupby(["coin", "window", "day"], as_index=False).agg(position=("position", "last"),
                                                                 value=("value", "last"), turn=("turn", "sum"))
    g = d.groupby(["coin", "window"])
    d["ret"], d["prev_pos"] = g.value.pct_change(), g.position.shift(1)
    d = d.dropna(subset=["ret"]).drop_duplicates(["day", "coin"])
    return d[["day", "coin", "window", "ret", "prev_pos", "turn"]]


def coin_days(version, coin_list):
    weights, rows = version_books(version)
    parts = []
    for k in weights:
        seen = set()
        for rec, cs in record_sources(rows[k]):
            want = [c for c in coin_list if c in cs and c not in seen]
            d = book_days(rec, want) if want else None
            if d is not None:
                seen |= {c[:-3] for c in d.coin.unique()}
                parts.append(d.assign(book=k, source=rec.relative_to(REPO).as_posix()))
    return pd.concat(parts, ignore_index=True), weights


# ---- the portfolio of a list ------------------------------------------------------------------------------------
def engine_cost(coin):
    return (ENGINE["fee_bps"] + ENGINE["slippage_bps"].get(f"{coin}USD", ENGINE["slippage_bps"]["default"])) / 1e4


def prev_close(coin):
    d = pd.read_csv(DATA / f"kraken_{coin}USD_1d.csv", usecols=["timestamp", "close"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    return d.drop_duplicates("day").set_index("day").close.sort_index().shift(1)


def portfolio(cd, weights, coin_list, account, venue):
    """The list's portfolio at `account`. `venue`: per coin {step, fee, spread, slip25, slip250} (the ranking's
    inputs). Returns the measures of each column, per year, per coin."""
    cd = cd[cd.coin.isin([c + "USD" for c in coin_list])]
    R = cd.pivot_table(index=["day", "coin"], columns="book", values="ret")
    P = cd.pivot_table(index=["day", "coin"], columns="book", values="prev_pos").reindex(R.index).fillna(0)
    T = cd.pivot_table(index=["day", "coin"], columns="book", values="turn").reindex(R.index).fillna(0)
    w = pd.Series(weights)[R.columns]
    f = sz.factors(R, P, w)
    coin = R.index.get_level_values("coin").str[:-3]
    have = R.notna()
    m = pd.Series(f["coin_factor"]).reindex(coin + "USD").to_numpy() * f["correlation_factor"] * f["max_drawdown_factor"]
    net = (R * w).sum(axis=1, min_count=1) * m
    turn = (T * w).where(have).sum(axis=1) * m
    gross = net + turn * np.array([engine_cost(c) for c in coin])
    alloc = (P * w).where(have).sum(axis=1) * m
    money = account / len(coin_list)
    closes = {c: prev_close(c) for c in set(coin)}
    unit = pd.Series([closes[c].get(d, np.nan) * venue[c]["step"] for (d, _), c in zip(R.index, coin)], index=R.index)
    u, ratio = units(alloc, money, unit)
    held = alloc.abs() > 1e-12
    notional = (alloc.abs() * money)[held].groupby(np.asarray(coin)[held.to_numpy()]).median()
    size = {c: order_size(notional.get(c, 0)) for c in set(coin)}
    fee = np.array([venue[c]["fee"] for c in coin])
    measured = np.array([venue[c]["fee"] + 0.5 * venue[c]["spread"] + venue[c][f"slip{size[c]}"] for c in coin])
    one = pd.Series(1.0, index=R.index)
    cols = {"unrounded, before costs": gross,
            "rounded, before costs": charge(gross, turn, ratio, 0.0),
            "rounded, after the fee": charge(gross, turn, ratio, fee),
            "rounded, after measured costs": charge(gross, turn, ratio, measured),
            "engine's costs, unrounded (as recorded)": charge(gross, turn, one, np.array([engine_cost(c) for c in coin]))}
    days = {k: v.dropna().groupby(level="day").mean() for k, v in cols.items()}
    out = {"coins": len(coin_list), "account": account, "money_per_coin": round(money, 2),
           "factors": {k: f[k] for k in ("correlation_factor", "worst_fall_at_the_factors", "max_drawdown_factor")},
           "held_coin_days_rounded_to_0": round(float((u[held] == 0).mean()), 3),
           "columns": {k: measures(v) for k, v in days.items()},
           # the same from 2022 on (data_use.md's check half), a span every list covers: lists starting in different
           # years compared on the same days
           "columns_from_2022": {k: measures(v[v.index >= "2022-01-01"]) for k, v in days.items()},
           "per_year": {k: {str(y): measures(s)["sharpe"] for y, s in v.groupby(v.index.year)} for k, v in days.items()
                        if k in ("unrounded, before costs", "rounded, after measured costs")},
           "per_coin": {}}
    after = cols["rounded, after measured costs"]
    for c in sorted(set(coin)):
        sel = coin == c
        g, a = gross[sel].dropna(), after[sel].dropna()
        sh = lambda s: round(float(s.mean() / s.std() * math.sqrt(365)), 2) if len(s) > 2 and s.std() > 0 else None
        uu = u[sel][held[sel]].abs()
        out["per_coin"][c] = {"coin_days": int(sel.sum()), "sharpe_before_costs": sh(g), "sharpe_after_costs": sh(a),
                              "coin_factor": f["coin_factor"][c + "USD"],
                              "units_normal_position": float(uu.median()) if len(uu) else None,
                              "held_days_at_0_units": round(float((uu == 0).mean()), 3) if len(uu) else None,
                              "measured_cost_bps": round(float(measured[sel][0]) * 1e4, 1),
                              "engine_cost_bps": round(engine_cost(c) * 1e4, 1), "order_size_usd": size[c]}
    return out
