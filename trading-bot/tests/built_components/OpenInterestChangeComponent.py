"""Spec of OpenInterestChangeComponent for the standard checks (component_harness.py), written with the data map's
series 3 (2026-12-17): its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
import math
CLASS = 'OpenInterestChangeComponent'
SETTINGS = [{}, {"period": 1}, {"period": 30}]


def hand(df, params):
    n = int(params.get("period", 7))
    oi = [float(x) for x in list(df["open_interest"])]
    now, then = oi[len(oi) - 1], oi[len(oi) - 1 - n]
    if not (now > 0 and then > 0):
        return float("nan")
    return math.log(now / then)
