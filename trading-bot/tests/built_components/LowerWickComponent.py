"""Spec of LowerWickComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LowerWickComponent'
SETTINGS = [{}, {"relative_to": "close"}, {"relative_to": "range", "base_period": 20}]


def hand(df, params):
    rel = params.get("relative_to", "range")
    n = int(params.get("base_period", 1))
    o = [float(x) for x in list(df["open"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for x in (o[t], h[t], l[t], c[t]):
        if x != x:
            return float("nan")
    body_bottom = o[t] if o[t] < c[t] else c[t]
    wick = body_bottom - l[t]
    if rel == "close":
        if not c[t] > 0:
            return float("nan")
        return wick / c[t] * 100.0
    total = 0.0
    for k in range(n):
        hi = h[t - k]
        lo = l[t - k]
        if hi != hi or lo != lo:
            return float("nan")
        total = total + (hi - lo)
    mean_range = total / n
    if mean_range == 0:
        return 0.0
    return wick / mean_range
