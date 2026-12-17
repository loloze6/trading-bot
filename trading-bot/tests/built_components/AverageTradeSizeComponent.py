"""Spec of AverageTradeSizeComponent for the standard checks (component_harness.py), written with the data map
(2026-12-17), when the trade count became readable: its settings (the defaults first) and a hand computation that uses
only the rows up to bar t."""
CLASS = 'AverageTradeSizeComponent'
SETTINGS = [{}, {"period": 3, "base_period": 14}, {"period": 7, "base_period": 90}]


def _size(df, n):
    v = [float(x) for x in list(df["volume"])][-n:]
    c = [float(x) for x in list(df["trade_count"])][-n:]
    if any(x != x for x in v + c) or sum(c) <= 0:
        return float("nan")
    return sum(v) / sum(c)


def hand(df, params):
    short, base = _size(df, int(params.get("period", 1))), _size(df, int(params.get("base_period", 30)))
    if short != short or base != base or base <= 0:
        return float("nan")
    return short / base - 1.0
