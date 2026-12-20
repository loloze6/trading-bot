"""Spec of LendingRateLevelComponent for the standard checks (component_harness.py), written with the merge of the data
mechanism's line on session B's (2026-12-18): its settings (the defaults first) and a hand computation that uses only
the rows up to bar t."""
CLASS = 'LendingRateLevelComponent'
SETTINGS = [{}, {"period": 5}, {"period": 30}]


def hand(df, params):
    n = int(params.get("period", 1))
    v = [float(x) for x in list(df["bitfinex_usd_lending"])][-n:]
    if any(x != x for x in v):
        return float("nan")
    return sum(v) / n * 365.0 * 100.0
