"""Spec of TradeCountRatioComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'TradeCountRatioComponent'
SETTINGS = [{}, {"period": 30}]


def hand(df, params):
    n = int(params.get("period", 30))
    if "trade_count" not in df.columns:
        return float("nan")
    c = []
    for x in list(df["trade_count"]):
        try:
            c.append(float(x))
        except (TypeError, ValueError):
            c.append(float("nan"))
    t = len(c) - 1
    today = c[t]
    if today != today:
        return float("nan")
    total = 0.0
    for k in range(1, n + 1):
        x = c[t - k]
        if x != x:
            return float("nan")
        total = total + x
    mean = total / n
    if not mean > 0:
        return float("nan")
    return today / mean - 1.0
