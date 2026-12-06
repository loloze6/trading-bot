"""Spec of LowerWickComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LowerWickComponent'
SETTINGS = [{}, {"relative_to": "close"}, {"relative_to": "range", "base_period": 20, "exclude_current": 0}, {"relative_to": "range", "base_period": 20}]


def hand(df, params):
    rt = params.get("relative_to", "range")
    bp = int(params.get("base_period", 1))
    ex = int(params.get("exclude_current", 0))
    op = [float(x) for x in list(df["open"])]
    hi = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    for x in (op[t], hi[t], lo[t], cl[t]):
        if x != x:
            return float("nan")
    body_low = op[t] if op[t] < cl[t] else cl[t]
    wick = body_low - lo[t]
    if rt == "close":
        if not cl[t] > 0:
            return float("nan")
        return wick / cl[t] * 100.0
    # base rows: t-ex-bp+1 .. t-ex
    total = 0.0
    for k in range(bp):
        i = t - ex - k
        if hi[i] != hi[i] or lo[i] != lo[i]:
            return float("nan")
        total = total + (hi[i] - lo[i])
    mean_range = total / bp
    if mean_range == 0:
        return 0.0
    return wick / mean_range
