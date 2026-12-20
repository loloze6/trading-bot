"""Spec of BreakoutInMeanRangesVolumeRatioComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BreakoutInMeanRangesVolumeRatioComponent'
SETTINGS = [{}, {"period": 6, "base_period": 30, "volume_period": 30}]


def hand(df, params):
    p = int(params.get("period", 6))
    b = int(params.get("base_period", 30))
    vp = int(params.get("volume_period", 30))
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    # prior high over bars t-p .. t-1
    hs = [h[t - k] for k in range(1, p + 1)]
    # bar ranges over bars t-b .. t-1
    rs = []
    for k in range(1, b + 1):
        rs.append((h[t - k], l[t - k]))
    # volumes over bars t-vp .. t-1
    vs = [v[t - k] for k in range(1, vp + 1)]
    for x in hs + vs + [c[t], v[t]]:
        if x != x:
            return float("nan")
    for hi, lo in rs:
        if hi != hi or lo != lo:
            return float("nan")
    H = hs[0]
    for x in hs:
        if x > H:
            H = x
    total_r = 0.0
    for hi, lo in rs:
        total_r += hi - lo
    B = total_r / b
    total_v = 0.0
    for x in vs:
        total_v += x
    V = total_v / vp
    if not V > 0:
        return float("nan")
    gap = c[t] - H
    if gap < 0:
        gap = 0.0
    depth = gap / B if B > 0 else 0.0
    return depth * (v[t] / V)
