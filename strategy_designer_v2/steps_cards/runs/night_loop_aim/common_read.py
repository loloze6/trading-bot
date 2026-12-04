"""Night loop aim: shared readers (read only). Rebuilds a version's daily return from its stored books and weights by
rule 6 (combine.portfolio), with each book's coin returns read once; the gain at equal risk (update.at_fall).
Why this cannot leak: finished records read after the fact; nothing here is read by a step or a rule."""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import combine as cb  # noqa: E402
import update as up  # noqa: E402
import boxes as bx  # noqa: E402

PORT = STEPS / "orchestration" / "combine" / "portfolios"
ANA = STEPS / "orchestration" / "portfolio_analysis"
OUT = Path(__file__).resolve().parent
BOOKS = json.loads((cb.REG / "books.json").read_text())
ROWS = {r["key"]: r for r in BOOKS}
_CR = {}


def cr(k):
    """A book's coin returns and positions on its common record (cached)."""
    if k not in _CR:
        x = cb.coin_returns(ROWS[k], up.COMMON)
        _CR[k] = None if x is None else x[~x.index.duplicated()]
    return _CR[k]


def version(v):
    return json.loads((PORT / v / "portfolio.json").read_text())


def weights_of(v):
    return {b["key"]: b["weight"] for b in version(v)["books"]}


def per_coin(weights, extra=None):
    """Rule 6 coin by coin (combine.per_coin), plus `extra`: {name: (weight, Series of returns by (day, coin))}."""
    ret = [cr(k).ret.rename(k) * w for k, w in weights.items() if cr(k) is not None]
    for n, (w, s) in (extra or {}).items():
        ret.append(s.rename(n) * w)
    R = pd.concat(ret, axis=1)
    return R.sum(axis=1, min_count=1).dropna()


def daily(weights, extra=None):
    return per_coin(weights, extra).groupby(level="day").mean().dropna()


def at_fall(r):
    return up.at_fall(r)


def yearly_at_fall(r):
    a = up.at_fall(r)
    return None if a is None else a["yearly"]


def wday_from(weights):
    """The window of each day, from the books' records (as portfolio_analysis: c.groupby('day').w.first())."""
    import analyse_portfolio as A
    parts = []
    for k in weights:
        b = A.book_coin_days(ROWS[k])
        if b is not None:
            parts.append(b[["day", "w"]])
    c = pd.concat(parts)
    return c.groupby("day").w.first()


def stats(r):
    return cb.stats(r)
