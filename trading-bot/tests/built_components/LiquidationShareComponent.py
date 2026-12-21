"""Spec of LiquidationShareComponent for the standard checks (component_harness.py), written with the data map's
series 3 (2026-12-17): its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LiquidationShareComponent'
SETTINGS = [{}, {"period": 3}, {"period": 14}]


def hand(df, params):
    n = int(params.get("period", 1))
    liq = [float(x) for x in list(df["liquidation_volume"])]
    buy = [float(x) for x in list(df["perp_buy_volume"])]
    sell = [float(x) for x in list(df["perp_sell_volume"])]
    sl, sv = 0.0, 0.0
    for k in range(n):
        i = len(liq) - 1 - k
        if liq[i] != liq[i] or buy[i] != buy[i] or sell[i] != sell[i]:
            return float("nan")
        sl, sv = sl + liq[i], sv + buy[i] + sell[i]
    if sv <= 0:
        return float("nan")
    return sl / sv
