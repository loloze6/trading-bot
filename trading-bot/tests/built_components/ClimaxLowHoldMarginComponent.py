"""Spec of ClimaxLowHoldMarginComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ClimaxLowHoldMarginComponent'
SETTINGS = [{}, {"window": 4, "base_period": 20, "base": "percent"}]


def hand(df, params):
    K = int(params.get("window", 4))
    B = int(params.get("base_period", 20))
    base = params.get("base", "percent")
    W = int(params.get("vol_window", 20))
    v = [float(x) for x in list(df["volume"])]
    lo = [float(x) for x in list(df["low"])]
    t = len(v) - 1
    # volumes of bars t-K-B .. t-1
    for i in range(t - K - B, t):
        if v[i] != v[i]:
            return float("nan")
    # the climax bar: largest volume over its own prior B-bar mean, most recent on a tie
    j = None
    best = None
    c = t - K
    while c <= t - 1:
        total = 0.0
        for i in range(c - B, c):
            total += v[i]
        avg = total / B
        if not avg > 0:
            return float("nan")
        ratio = v[c] / avg
        if best is None or ratio >= best:
            best = ratio
            j = c
        c += 1
    # lows of bars j .. t
    for i in range(j, t + 1):
        if lo[i] != lo[i]:
            return float("nan")
    if not lo[j] > 0:
        return float("nan")
    lowest = lo[j + 1]
    for i in range(j + 2, t + 1):
        if lo[i] < lowest:
            lowest = lo[i]
    margin = lowest - lo[j]
    if margin < 0:
        margin = 0.0
    frac = margin / lo[j]
    if base == "percent":
        return frac * 100.0
    cl = [float(x) for x in list(df["close"])]
    for i in range(t - W, t + 1):
        if cl[i] != cl[i] or not cl[i] > 0:
            return float("nan")
    s = 0.0
    for i in range(t - W + 1, t + 1):
        s += abs(cl[i] / cl[i - 1] - 1.0)
    m = s / W
    if m == 0:
        return 0.0
    return frac / m
