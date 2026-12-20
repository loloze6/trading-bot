"""Spec of PerpBuyShareComponent for the standard checks (component_harness.py), written with the data map (2026-12-17:
the flow theme read on the venue's own perpetual): its settings (the defaults first) and a hand computation that uses
only the rows up to bar t."""
CLASS = 'PerpBuyShareComponent'
SETTINGS = [{}, {"period": 3}, {"period": 14}]


def hand(df, params):
    n = int(params.get("period", 1))
    buy = [float(x) for x in list(df["perp_buy_volume"])]
    sell = [float(x) for x in list(df["perp_sell_volume"])]
    sb, st = 0.0, 0.0
    for k in range(n):
        i = len(buy) - 1 - k
        if buy[i] != buy[i] or sell[i] != sell[i]:
            return float("nan")
        sb, st = sb + buy[i], st + buy[i] + sell[i]
    if st <= 0:
        return float("nan")
    return sb / st - 0.5
