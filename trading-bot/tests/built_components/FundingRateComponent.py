"""Spec of FundingRateComponent for the standard checks (component_harness.py), written with the data map
(2026-12-17), when the setting `period` was added: its settings (the defaults first) and a hand computation that uses
only the rows up to bar t."""
CLASS = 'FundingRateComponent'
SETTINGS = [{}, {"period": 7}, {"period": 24}]


def hand(df, params):
    n = int(params.get("period", 1))
    r = [float(x) for x in list(df["funding_rate"])]
    total = 0.0
    for k in range(n):
        x = r[len(r) - 1 - k]
        if x != x:
            return float("nan")
        total = total + x
    return -(total / n) * 10000.0
