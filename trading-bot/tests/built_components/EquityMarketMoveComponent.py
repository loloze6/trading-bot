"""Spec of EquityMarketMoveComponent for the standard checks (component_harness.py), written with the data map
(2026-12-17): its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
import math
CLASS = 'EquityMarketMoveComponent'
SETTINGS = [{}, {"period": 1}, {"period": 60}]


def hand(df, params):
    n = int(params.get("period", 20))
    x = [float(v) for v in list(df["sp500"])]
    now, then = x[len(x) - 1], x[len(x) - 1 - n]
    if not (now > 0 and then > 0):
        return float("nan")
    return math.log(now / then)
