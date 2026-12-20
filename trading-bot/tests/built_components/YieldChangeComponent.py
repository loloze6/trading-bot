"""Spec of YieldChangeComponent for the standard checks (component_harness.py), written with the merge of the data
mechanism's line on session B's (2026-12-18): its settings (the defaults first) and a hand computation that uses only
the rows up to bar t."""
CLASS = 'YieldChangeComponent'
SETTINGS = [{}, {"period": 5, "maturity": "10y"}, {"period": 60, "maturity": "10y-2y"}]


def hand(df, params):
    n = int(params.get("period", 20))
    m = params.get("maturity", "2y")
    ten = [float(x) for x in list(df["us_10y_yield"])]
    two = [float(x) for x in list(df["us_2y_yield"])]
    y = {"2y": two, "10y": ten, "10y-2y": [a - b for a, b in zip(ten, two)]}[m]
    now, then = y[-1], y[-(n + 1)]
    if now != now or then != then:
        return float("nan")
    return now - then
