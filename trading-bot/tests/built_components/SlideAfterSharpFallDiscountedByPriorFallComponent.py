"""Spec of SlideAfterSharpFallDiscountedByPriorFallComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'SlideAfterSharpFallDiscountedByPriorFallComponent'
SETTINGS = [{}, {"lag": 2, "vol_period": 20, "k": 2.0, "prior_period": 60}]


def hand(df, params):
    import math
    lag = int(params.get("lag", 2))
    n = int(params.get("vol_period", 20))
    k = float(params.get("k", 2.0))
    p = int(params.get("prior_period", 60))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    e = t - lag
    used = [c[j] for j in range(e - n, e + 1)] + [c[e - 1 - p], c[t]]
    for x in used:
        if x != x:
            return float("nan")
        if not x > 0:
            return float("nan")
    rets = []
    for j in range(e - n + 1, e + 1):
        rets.append(c[j] / c[j - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var += (x - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if not s > 0:
        return 0.0
    if not (rets[-1] / s <= -k):
        return 0.0
    slide = (c[e] - c[t]) / c[e] / s
    if slide < 0:
        slide = 0.0
    fall = -(c[e - 1] / c[e - 1 - p] - 1.0)
    if fall < 0:
        fall = 0.0
    return slide / (1.0 + fall * 100.0)
