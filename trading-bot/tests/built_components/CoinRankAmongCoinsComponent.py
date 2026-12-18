"""Spec of CoinRankAmongCoinsComponent for the standard checks (component_harness.py), rewritten 2026-12-18 with the run's other
coins raw (data/other_coins.py): its settings (the defaults first) and a hand computation from the raw columns
(close, other_close_<k>) that uses only the rows up to bar t."""
import math

CLASS = 'CoinRankAmongCoinsComponent'
SETTINGS = [{}, {"period": 5}, {"period": 60}]


def _closes(df, t):
    """The traded coin's close and the other coins' closes at row t (the columns other_close_<k>, k in order)."""
    ks = sorted(int(c[len("other_close_"):]) for c in df.columns if c.startswith("other_close_"))
    row = df.iloc[t]
    return float(row["close"]), [float(row[f"other_close_{k}"]) for k in ks]


def _move(now, then):
    if now == now and then == then and now > 0 and then > 0:
        return math.log(now) - math.log(then)
    return float("nan")


def _moves(df, t):
    """(the traded coin's move at row t, the other coins' moves at row t): log(close t / close t - 1), NaN when a close
    is missing or not above 0."""
    o1, others1 = _closes(df, t)
    o0, others0 = _closes(df, t - 1)
    return _move(o1, o0), [_move(a, b) for a, b in zip(others1, others0)]


def _market(df, t):
    own, others = _moves(df, t)
    counted = [x for x in [own] + others if x == x]
    return sum(counted) / len(counted) if counted else float("nan")


def hand(df, params):
    n = int(params.get("period", 20))
    t = len(df) - 1
    ranks = []
    for k in range(n):
        own, others = _moves(df, t - k)
        counted = [x for x in others if x == x]
        if own != own or not counted:
            return float("nan")
        below = sum(1.0 for x in counted if x < own) + sum(0.5 for x in counted if x == own)
        ranks.append(below / len(counted))
    return sum(ranks) / n - 0.5
