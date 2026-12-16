"""decisions: the why step's input (card: ../card.md). One row per strategy, coin and day of the explore half, in the
frame that sets the portfolio's size (the facts step's frame): the strategy's decision at the previous close split into
its parts, the coin's move of the day, and the row's term in the sizing's daily series.

The parts of the position held into the day (the bot's chain, `trading-bot/core/trading_bot.py`), each a position:
  signal    the target the forecast asks, after the sizing (`sizing_target_allocation`), split by component in
            proportion to each component's share of the contributions (`weighted_contribution`, which add up to the
            forecast before its cap)
  hold      what the holding period adds to that target (`holding_target_allocation` minus the signal; 0 without one)
  gate      what the trade gate and execution leave on top (the position held minus the target after the hold)
They add up to the position. The day's term: scale x (position x move + rest), rest being the costs and the trading
within the day (the record's own return minus position x move); scale = the strategy's weight x the coin's factor x the
correlation factor / the coins of the day (`sizing.md`).

Read from the engine's full per-bar records (`runs/WHY_RECORDS_RUN.md`), found under reasoning/why/records/*/<id>/.
Why this cannot leak: a description of finished records; every part is the one decided at the previous close; no day
after 2021-12-31 and no final coin is read.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
STEPS = REASONING.parent
ROOT = STEPS.parents[1]
for _p in (STEPS / "common", REASONING / "comparison" / "helper", REASONING / "room" / "helper",
           STEPS / "orchestration" / "common_record" / "helper", STEPS / "04_backtest" / "helper",
           ROOT / "live_preparation" / "coin_choice" / "helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

RECORDS = STEP / "records"
EXPLORE_START, EXPLORE_END = pd.Timestamp("2016-01-01"), pd.Timestamp("2021-12-31")   # common/data_use.md, section 2
PREFIX = "debug_info.components."


def record_dirs(rid, root=RECORDS):
    """Every folder holding the strategy's full record (a strategy run in several parts has several)."""
    return sorted(p for p in root.glob(f"*/{rid}") if p.is_dir())


def daily(rid, coins, root=RECORDS, start=EXPLORE_START, end=EXPLORE_END):
    """The strategy's days: per coin and day, the last bar's values, and the previous day's (the decision held into
    the day). Columns: day, coin, ret, move, pos, signal, hold, gate, regime, and one column per component (its part
    of the signal, a position)."""
    files = [f for d in record_dirs(rid, root) for f in d.glob("*USD/w*/bars.csv.gz") if f.parts[-3][:-3] in coins]
    if not files:
        raise FileNotFoundError(f"no full record of {rid} under {root}")
    parts = []
    for f in files:
        head = pd.read_csv(f, nrows=0).columns
        comp = [c for c in head if c.startswith(PREFIX) and c.endswith(".weighted_contribution")]
        cols = ["timestamp", "close", "forecast", "postRebalance_current_allocation", "postRebalance_total_value",
                "sizing_target_allocation", "regime"] + (["holding_target_allocation"] if "holding_target_allocation" in head else []) + comp
        b = pd.read_csv(f, usecols=[c for c in cols if c in head])
        b["day"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        d = b.groupby("day").last()
        prev = d.shift(1)
        out = pd.DataFrame({"ret": d.postRebalance_total_value.pct_change(), "move": d.close.pct_change(),
                            "pos": prev.postRebalance_current_allocation.fillna(0.0), "regime": prev.regime})
        sig = prev.sizing_target_allocation.fillna(0.0) if "sizing_target_allocation" in prev else prev.forecast.fillna(0.0) / 10
        held = prev.holding_target_allocation.fillna(0.0) if "holding_target_allocation" in prev else sig
        out["signal"], out["hold"], out["gate"] = sig, held - sig, out.pos - held
        # each component's share of the contributions (they add up to the forecast, before the forecast's cap of
        # +-20: shares of their sum, so that the components add up to the signal exactly)
        tot = prev[comp].fillna(0.0).sum(axis=1) if comp else pd.Series(0.0, index=prev.index)
        for c in comp:
            name = c[len(PREFIX):-len(".weighted_contribution")]
            share = (prev[c].fillna(0.0) / tot).where(tot.abs() > 1e-12, 0.0)
            out["c:" + name] = share * sig
        out["coin"], out["window"] = f.parts[-3][:-3], f.parent.name
        parts.append(out.dropna(subset=["ret", "move"]).reset_index())
    x = pd.concat(parts, ignore_index=True).sort_values(["coin", "day", "window"])
    x = x.drop_duplicates(["day", "coin"])                       # a day in two windows: the first (as book_days)
    x = x[(x.day >= start) & (x.day <= end)]
    comps = [c for c in x.columns if c.startswith("c:")]
    x[comps] = x[comps].fillna(0.0)
    return x.reset_index(drop=True)


def missing_coins(row, coins, root=RECORDS):
    """The coins the strategy's committed common record has (its chart file) and its full record lacks: a full
    record still being made. Read before a frame is built."""
    import gzip
    chart = STEPS / "04_backtest" / row["run"] / "common" / "backtests" / row["id"] / "chart_bars.csv.gz"
    with gzip.open(chart, "rt") as fh:
        next(fh)
        have = {line.split(",", 1)[0][:-3] for line in fh}
    found = {f.name[:-3] for d in record_dirs(row["id"], root) for f in d.glob("*USD") if f.is_dir()}
    return sorted((have & set(coins)) - found)


def frame(portfolio, root=RECORDS, start=EXPLORE_START, end=EXPLORE_END, allow_missing=False, book=None, weights=None):
    """Every held strategy's days, with its scale in the sizing's series (the facts step's frame: the common records'
    coins, the coin factors and the correlation factor measured by `sizing.factors`). Returns (rows, info). Refuses
    when a strategy's full record lacks a coin its common record has (allow_missing: those strategies are left out,
    and named in info, for a look while the records are being made). `book` and `weights`: a Book already loaded (with
    a candidate joined) and the weights to read it with; by default the portfolio file's book and weights."""
    import coins as coin_rules
    import portfolio_book as pb
    import sizing as sz
    B = book if book is not None else pb.Book(538.0, portfolio)
    R, P, w = B.common_records(weights)       # book, weights: a portfolio with a candidate added (the check's frame)
    f = sz.factors(R, P, w, [c + "USD" for c in B.coins])
    cf, corr = {k[:-3]: v for k, v in f["coin_factor"].items()}, f["correlation_factor"]
    coins = sorted(set(cf) - set(coin_rules.FINAL))
    rows, left_out = [], {}
    for key in w.index:
        rid = B.rows[key]["id"]
        miss = missing_coins(B.rows[key], coins, root)
        if miss:
            if not allow_missing:
                raise FileNotFoundError(f"{rid}: no full record for {miss}")
            left_out[pb.short(key)] = miss
            continue
        d = daily(rid, coins, root, start, end)
        # the coin-days of the frame that sets the size (the strategy's common record): a full record made on data
        # extended since has more; they are left out, so that the why reads what the size was measured on
        have = R[key].dropna().index
        have = pd.MultiIndex.from_arrays([have.get_level_values("day"), have.get_level_values("coin").str[:-3]])
        d = d[pd.MultiIndex.from_arrays([d.day, d.coin]).isin(have)]
        d["strategy"], d["short"], d["weight"] = key, pb.short(key), float(w[key])
        rows.append(d)
    x = pd.concat(rows, ignore_index=True)
    comps = [c for c in x.columns if c.startswith("c:")]
    x[comps] = x[comps].fillna(0.0)                              # another strategy's components: 0
    ix = R.index[R.index.get_level_values("coin").str[:-3].isin(coins)]            # the sizing's coin-days (room.observations)
    n_day = pd.Series(1, index=ix).groupby(level="day").size()
    x["scale"] = x.weight * x.coin.map(cf) * corr / x.day.map(n_day)
    x["value"] = x.scale * x.ret
    x["rest"] = x.ret - x.pos * x.move
    mkt = x.drop_duplicates(["day", "coin"]).groupby("day").move.mean()
    x["market"] = x.day.map(mkt)
    usual = x.drop_duplicates(["day", "coin"]).assign(a=lambda t: t.move.abs()).groupby("coin").a.median()
    x["move_vs_usual"] = x.move / x.coin.map(usual)
    assert not set(coin_rules.FINAL) & set(x.coin), "a final coin was read"
    info = {"portfolio": str(portfolio), "strategies": len(w), "coins": coins, "correlation_factor": corr,
            "coin_factor": cf, "days": int(x.day.nunique()), "rows": len(x), "left_out": left_out}
    return x, info


def config_elements(row):
    """The strategy's design as its config states it (the plan's config, found as the common record finds it):
    each component's id, class and parameters, the market type it acts in, the holding period, the sizing."""
    import json
    import common_record as cr
    plan, _, _ = cr.find_plan(row["run"], row["id"])
    c = json.loads(plan.with_name(plan.stem + "_config.json").read_text())
    s = c.get("strategies", c)
    comps = {}
    for regime, v in (s.get("regimes") or {}).items():
        for k in (v or {}).get("components", []):
            comps[k["id"]] = {"class": k["class"].rsplit(".", 1)[-1], "params": k.get("params", {}),
                              "weight": k.get("weight"), "acts in": regime}
    det = c.get("regime_detector") or {}
    if not (det.get("rules") or det.get("components")):        # no market-type rule: the strategy acts in every market
        for v in comps.values():
            v["acts in"] = "every market"
    return {"components": comps, "holding_bars": s.get("min_holding_bars"), "bar": row.get("bar"),
            "sizing": (s.get("sizing") or {}).get("kind")}
