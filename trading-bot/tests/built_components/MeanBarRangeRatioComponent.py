"""Spec of MeanBarRangeRatioComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'MeanBarRangeRatioComponent'
SETTINGS = [{}, {"long_period": 360, "short_period": 42}, {"long_period": 90, "short_period": 10, "range": "relative", "form": "expansion"}]


def hand(df, params):
    lp = int(params.get("long_period", 360))
    sp = int(params.get("short_period", 42))
    kind = params.get("range", "absolute")
    form = params.get("form", "ratio")
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(h) - 1
    ranges = []
    for k in range(lp):
        i = t - k
        hi = h[i]
        lo = l[i]
        if hi != hi or lo != lo:
            return float("nan")
        width = hi - lo
        if kind == "relative":
            cl = c[i]
            if cl != cl or not cl > 0:
                return float("nan")
            width = width / cl
        ranges.append(width)  # ranges[0] is bar t, ranges[k] is bar t-k
    total_long = 0.0
    for x in ranges:
        total_long = total_long + x
    L = total_long / lp
    total_short = 0.0
    for k in range(sp):
        total_short = total_short + ranges[k]
    Q = total_short / sp
    if form == "expansion":
        if not L > 0:
            return float("nan")
        return Q / L - 1.0
    if not Q > 0:
        return float("nan")
    return L / Q
