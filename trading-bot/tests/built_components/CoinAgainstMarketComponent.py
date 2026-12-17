"""Spec of CoinAgainstMarketComponent for the standard checks (component_harness.py), written with the market layer
(2026-12-17): its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
import math

CLASS = 'CoinAgainstMarketComponent'
SETTINGS = [{}, {"period": 5}, {"period": 60}]


def hand(df, params):
    n = int(params.get("period", 20))
    c = [float(x) for x in list(df["close"])]
    r = [float(x) for x in list(df["market_return"])]
    t = len(c) - 1
    if not (c[t] > 0 and c[t - n] > 0):
        return float("nan")
    market = 0.0
    for k in range(n):
        x = r[t - k]
        if x != x:
            return float("nan")
        market = market + x
    return math.log(c[t] / c[t - n]) - market
