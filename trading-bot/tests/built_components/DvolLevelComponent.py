"""Spec of DvolLevelComponent for the standard checks (component_harness.py), written with the data map (2026-12-17,
crypto's own implied volatility): its settings (the defaults first) and a hand computation that uses only the rows up
to bar t."""
CLASS = 'DvolLevelComponent'
SETTINGS = [{}, {"period": 5}, {"period": 20}]


def hand(df, params):
    n = int(params.get("period", 1))
    v = [float(x) for x in list(df["dvol"])][-n:]
    if any(x != x for x in v):
        return float("nan")
    return sum(v) / n
