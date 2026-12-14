"""Spec of CloseFromMidRangeInMeanRangesComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'CloseFromMidRangeInMeanRangesComponent'
SETTINGS = [{}, {"base_period": 20}, {"base": "percent"}]


def hand(df, params):
    bp = int(params.get("base_period", 20))
    base = params.get("base", "mean_range")
    hi = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    h, l, c = hi[t], lo[t], cl[t]
    if h != h or l != l or c != c:
        return float("nan")
    middle = (h + l) / 2.0
    if base == "percent":
        if not c > 0:
            return float("nan")
        return (c - middle) / c * 100.0
    total = 0.0
    for k in range(bp):
        a = hi[t - k]
        b = lo[t - k]
        if a != a or b != b:
            return float("nan")
        total = total + (a - b)
    mean_range = total / bp
    if mean_range == 0:
        return 0.0
    return (c - middle) / mean_range
