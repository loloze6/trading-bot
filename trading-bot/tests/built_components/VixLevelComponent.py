"""Spec of VixLevelComponent for the standard checks (component_harness.py), written with the data map (2026-12-17):
its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'VixLevelComponent'
SETTINGS = [{}, {"period": 5}, {"period": 30}]


def hand(df, params):
    n = int(params.get("period", 1))
    x = [float(v) for v in list(df["vix"])]
    total = 0.0
    for k in range(n):
        v = x[len(x) - 1 - k]
        if v != v:
            return float("nan")
        total = total + v
    return total / n
