"""Spec of LegFallSpeedInUsualMovesComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LegFallSpeedInUsualMovesComponent'
SETTINGS = [{}, {"period": 90, "vol_period": 30}]


def hand(df, params):
    import math
    p = int(params.get("period", 90))
    vp = int(params.get("vol_period", 30))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(p, vp + 1)
    for i in range(t - need + 1, t + 1):
        x = c[i]
        if x != x or not x > 0:
            return float("nan")
    # the highest close of bars t-p+1 .. t; the most recent one on a tie
    H = None
    j = None
    for i in range(t - p + 1, t + 1):
        if H is None or c[i] >= H:
            H = c[i]
            j = i
    k = t - j
    if k == 0:
        return 0.0
    rets = []
    for i in range(t - vp + 1, t + 1):
        rets.append(c[i] / c[i - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var += (x - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if not s > 0:
        return 0.0
    depth = (H - c[t]) / H
    if depth < 0:
        depth = 0.0
    return depth / k / s
