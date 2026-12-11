"""Spec of FallDiscountedByLargestVolumeRangeMultipleComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'FallDiscountedByLargestVolumeRangeMultipleComponent'
SETTINGS = [{}, {"fall_period": 20, "window": 20, "base_period": 90}, {"fall_period": 60, "window": 20, "base_period": 90, "reference": "high"}]


def hand(df, params):
    fp = int(params.get("fall_period", 20))
    w = int(params.get("window", 20))
    b = int(params.get("base_period", 90))
    ref = params.get("reference", "close_ago")
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    nan = float("nan")

    def isnan(x):
        return x != x

    # the fall
    if ref == "high":
        vals = [c[t - k] for k in range(fp)]
        for x in vals:
            if isnan(x):
                return nan
        H = vals[0]
        for x in vals:
            if x > H:
                H = x
        if not H > 0:
            return nan
        F = (H - c[t]) / H * 100.0
        if F < 0:
            F = 0.0
    else:
        c0 = c[t - fp]
        if isnan(c0) or isnan(c[t]) or not c0 > 0:
            return nan
        ret = c[t] / c0 - 1.0
        F = -ret * 100.0 if ret < 0 else 0.0

    # the largest volume-times-range multiple of the window
    best = None
    for i in range(t - w + 1, t + 1):
        if isnan(v[i]) or isnan(h[i]) or isnan(l[i]):
            return nan
        vs = 0.0
        rs = 0.0
        for j in range(i - b, i):
            if isnan(v[j]) or isnan(h[j]) or isnan(l[j]):
                return nan
            vs += v[j]
            rs += h[j] - l[j]
        vm = vs / b
        rm = rs / b
        if not vm > 0:
            return nan
        rr = (h[i] - l[i]) / rm if rm != 0 else 0.0
        m = v[i] / vm * rr
        if best is None or m > best:
            best = m
    excess = best - 1.0
    if excess < 0:
        excess = 0.0
    return F / (1.0 + excess)
