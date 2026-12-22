"""combine, the box reader (card: ../card.md, "The words"; common/regime.md): for each book of the similarity
register, its presence in each box (a regime and a side), the market's own share of each regime on the same
coins and dates, its times the market, its boxes (presence at least 10 %), and its mean daily return on its days in a
position inside its boxes.

  VENV_PYTHON orchestration/combine/helper/boxes.py [--kind paying] [--out FILE]

A coin-day is one coin on one day, read at the day's last bar (hourly books too). The position held at a day's close
earns the next day's return; that day is read in the box of the position's side and the coin's regime at the close
it was decided on, read from the record's columns (common/regime.md, the regime's contract, rule 3; a record made before
the contract gets them by step 4's own calculation, in memory). A coin-day whose regime is unknown (a history too short,
or an element not held 20 days) is left out of the shares.
Why this cannot leak: it reads finished records after the fact; each day's regime uses closes up to that day.
"""
import argparse, json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
REGISTER = STEPS / "orchestration" / "ideas_similarities_check" / "register"
sys.path.insert(0, str(STEPS / "common"))
import regime as R  # noqa: E402
from regime import REGIMES  # noqa: E402
from lib import coin_days  # noqa: E402
from coins import DATA  # noqa: E402  (the price files of the run's series)

PLACE = 0.10                           # the card's rule 1: a box holding at least 10 % of its days in a position
DIGITS = 5                             # a box's numbers in a file (boxes.csv), rounded for a reader: display only
SHOWN = ("presence", "market", "times_market", "return", "t")   # the numbers rounded there
BOXES = [(p, s) for p in REGIMES for s in ("long", "short")]


def day_regimes(b, record, data=DATA):
    """Each coin-day's regime at the day's close (the combined regime, None when unknown), read from the record's
    columns at the day's last bar (`b`: lib.coin_days of the record, its `timestamp` and the columns when it holds
    them); a record made before the contract (2026-11-30) gets them from step 4's own calculation (regime.with_columns).
    THE ONE PLACE the box reader and the portfolio's analysis read a regime: they compute none."""
    out = pd.Series(None, index=b.index, dtype=object)
    for coin, g in b.groupby("coin"):
        s = R.with_columns(g, coin, record, data)
        t, a = s[R.COLUMNS["trend"]].to_numpy(), s[R.COLUMNS["agitation"]].to_numpy()
        known = (t != R.UNKNOWN) & (a != R.UNKNOWN)
        out.loc[g.index] = [f"{x} {y}" if k else None for x, y, k in zip(t, a, known)]
    return out


def daily_regimes(coin, days, data=None):
    """The coin's regime at the close of each of `days` by the regime contract's DAILY calculation (common/regime.md:
    `regime.bar_states` at 1d, the standard method, the coin's daily price file with all its history), whatever record
    or book reads it (the combined regime, None when unknown or when the file has no such day). The one place a
    coin-day's regime is read for the coin itself rather than for a book (the direction's need, common/direction.md).
    Why this cannot leak: a day's state uses closes up to that day's close."""
    s = R.bar_states(coin, "1d", None, DATA if data is None else data)
    at = s.reindex(pd.DatetimeIndex(pd.to_datetime(pd.Series(days)).to_numpy()))
    t, a = at[R.COLUMNS["trend"]].to_numpy(), at[R.COLUMNS["agitation"]].to_numpy()
    return [f"{x} {y}" if isinstance(x, str) and isinstance(y, str) and R.UNKNOWN not in (x, y) else None
            for x, y in zip(t, a)]


def t_of(returns):
    """The evidence on a box's mean return (rule 2, topic 63): the mean over its standard error, t = mean / sd x
    sqrt(n), on the box's next-day returns; None under 2 returns or with no spread. Step 5's level of evidence is
    |t| >= 2. Each coin-day counts as one observation: same-day moves across coins make t larger than it should be, so
    it errs toward calling a box losing."""
    x = returns.dropna()
    sd = x.std() if len(x) > 1 else 0.0
    return float(x.mean() / sd * len(x) ** 0.5) if sd and sd > 0 else None


def read_book(record, data=DATA):
    """The book's presence, market share, times the market, return and its evidence (t) per box, and its boxes."""
    b = coin_days(record)
    if b is None or b.empty:
        return None
    b["regime"] = day_regimes(b, record, data)
    g = b.groupby(["coin", "window"])
    b["next_return"] = g.value.shift(-1) / b.value - 1            # what the position held at this close earned
    known = b[b.regime.notna()]
    held = known[known.position.abs() > 1e-9].copy()
    held["side"] = held.position.gt(0).map({True: "long", False: "short"})
    out = {}
    for p, s in BOXES:
        inbox = held[(held.regime == p) & (held.side == s)]
        presence = len(inbox) / len(held) if len(held) else 0.0
        market = (known.regime == p).mean() if len(known) else 0.0
        out[(p, s)] = {"presence": presence, "market": market, "times_market": presence / market if market else None,
                       "return": inbox.next_return.mean() if len(inbox) else None, "t": t_of(inbox.next_return),
                       "days": len(inbox)}
    boxes = [k for k, v in out.items() if v["presence"] >= PLACE]
    inside = held[[(p, s) in boxes for p, s in zip(held.regime, held.side)]]
    return {"boxes": boxes, "cells": out, "days_held": len(held), "return_in_boxes": inside.next_return.mean() if len(inside) else None}


def research_record(r):
    """A register book's research record."""
    return STEPS / "04_backtest" / r["run"] / "backtests" / r["id"]


def table(books, record_of=research_record, data=DATA):
    """The rows of boxes.csv for these register books (one per book and box; a book with no record: one row with its
    status), UNROUNDED: what every decision reads (rule 1's placement, rule 2's return in each box). Rounding is for a
    file only (`for_file`)."""
    rows = []
    for r in books:
        res = read_book(record_of(r), data=data)
        if res is None:
            rows.append({"key": r["key"], "status": "no record on this machine"}); continue
        for (p, s), v in res["cells"].items():
            rows.append({"key": r["key"], "run": r["run"], "id": r["id"], "side": r.get("side"), "regime": p, "box_side": s,
                         **v, "in_boxes": (p, s) in res["boxes"], "return_in_boxes": res["return_in_boxes"],
                         "days_held": res["days_held"]})
    return pd.DataFrame(rows)


def shown(x):
    """A box's number as a reader sees it (a file, a log): rounded to DIGITS decimals. Display only."""
    return round(x, DIGITS) if isinstance(x, float) else x


def for_file(t):
    """The rows as a file shows them (boxes.csv): a box's numbers rounded to DIGITS decimals, for a reader. No decision
    reads this (2026-12-04, NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md: a rounded 0.0 failed a box earning +0.037 bps)."""
    t = t.copy()
    for n in SHOWN:
        if n in t:
            t[n] = t[n].map(shown)
    return t


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--kind", default="paying")
    a.add_argument("--out", type=Path, default=HERE.parent / "boxes.csv")
    args = a.parse_args()
    books = [r for r in json.loads((REGISTER / "books.json").read_text()) if r.get("kind", "paying") == args.kind]
    t = table(books)
    for_file(t).to_csv(args.out, index=False)
    print(f"boxes: {t.key.nunique() if len(t) else 0} books -> {args.out}")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
