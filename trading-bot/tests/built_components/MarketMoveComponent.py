"""Spec of MarketMoveComponent for the standard checks (component_harness.py), written with the market layer
(2026-12-17): its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'MarketMoveComponent'
SETTINGS = [{}, {"period": 5}, {"period": 60}]


def hand(df, params):
    n = int(params.get("period", 20))
    r = [float(x) for x in list(df["market_return"])]
    total = 0.0
    for k in range(n):
        x = r[len(r) - 1 - k]
        if x != x:
            return float("nan")
        total = total + x
    return total
