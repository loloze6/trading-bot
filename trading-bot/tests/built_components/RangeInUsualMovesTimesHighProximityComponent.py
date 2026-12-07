"""Spec of RangeInUsualMovesTimesHighProximityComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'RangeInUsualMovesTimesHighProximityComponent'
SETTINGS = [{}, {"vol_period": 20, "period": 20}]


def hand(df, params):
    import math
    vp = int(params.get("vol_period", 20))
    p = int(params.get("period", 20))
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    need = max(vp + 1, p)
    for k in range(need):
        if c[t - k] != c[t - k]:
            return float("nan")
    if h[t] != h[t] or l[t] != l[t]:
        return float("nan")
    if not c[t] > 0:
        return float("nan")
    # one-bar returns j = t-vp+1 .. t
    rets = []
    for j in range(t - vp + 1, t + 1):
        if not c[j - 1] > 0:
            return float("nan")
        rets.append(c[j] / c[j - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var = var + (x - m) * (x - m)
    s = math.sqrt(var / (len(rets) - 1))
    # highest close of bars t-p+1 .. t
    H = c[t]
    for k in range(p):
        if c[t - k] > H:
            H = c[t - k]
    if not H > 0:
        return float("nan")
    D = (H - c[t]) / H * 100.0
    if s == 0:
        return 0.0
    return (h[t] - l[t]) / c[t] / s * (1.0 / (1.0 + D))
