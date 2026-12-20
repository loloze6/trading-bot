"""Spec of TakerBuyShareComponent for the standard checks (component_harness.py), written with the data map's series
2 (2026-12-17): its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'TakerBuyShareComponent'
SETTINGS = [{}, {"period": 7}, {"period": 30}]


def hand(df, params):
    n = int(params.get("period", 1))
    b = [float(x) for x in list(df["taker_buy_volume"])]
    v = [float(x) for x in list(df["taker_total_volume"])]
    sb, sv = 0.0, 0.0
    for k in range(n):
        x, y = b[len(b) - 1 - k], v[len(v) - 1 - k]
        if x != x or y != y:
            return float("nan")
        sb, sv = sb + x, sv + y
    if sv <= 0:
        return float("nan")
    return sb / sv - 0.5
