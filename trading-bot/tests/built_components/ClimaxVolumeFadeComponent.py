"""Spec of ClimaxVolumeFadeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ClimaxVolumeFadeComponent'
SETTINGS = [{}, {"window": 4, "base_period": 20, "multiple": 2.0}]


def hand(df, params):
    import math
    w = int(params.get("window", 4))
    b = int(params.get("base_period", 20))
    mult = float(params.get("multiple", 2.0))
    v = [float(x) for x in list(df["volume"])]
    cl = [float(x) for x in list(df["close"])]
    lo = [float(x) for x in list(df["low"])]
    t = len(v) - 1
    # every value read must be finite
    vals = v[t - w - b:t + 1] + cl[t - w + 1:t + 1] + lo[t - w:t]
    for x in vals:
        if x != x:
            return float("nan")

    def mean_of(xs):
        s = 0.0
        for x in xs:
            s += x
        return s / len(xs)

    # the climax: the largest volume over its own prior base_period-bar mean, latest wins a tie
    best = None
    best_c = None
    c = t - w
    while c <= t - 1:
        base = []
        k = 1
        while k <= b:
            base.append(v[c - k])
            k += 1
        m = mean_of(base)
        if not m > 0:
            return float("nan")
        r = v[c] / m
        if best is None or r >= best:
            best = r
            best_c = c
        c += 1
    c = best_c
    if best < mult:
        return 0.0
    lowest_close = cl[c + 1]
    for i in range(c + 1, t + 1):
        if cl[i] < lowest_close:
            lowest_close = cl[i]
    if lowest_close < lo[c]:
        return 0.0
    since = [v[i] for i in range(c + 1, t + 1)]
    a = mean_of(since)
    if not a > 0 or not v[c] > 0:
        return float("nan")
    x = math.log(v[c] / a)
    return x if x > 0 else 0.0
