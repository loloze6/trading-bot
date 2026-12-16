"""Spec of DepthBelowHighTimesVolatilityComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'DepthBelowHighTimesVolatilityComponent'
SETTINGS = [{}, {"period": 20, "vol_period": 30}]


def hand(df, params):
    import math
    n = int(params.get("period", 20))
    vp = int(params.get("vol_period", 30))
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    need = max(n, vp + 1)
    for k in range(need):
        x = cl[t - k]
        if x != x:
            return float("nan")
    # highest close of bars t-n+1 .. t
    H = cl[t]
    for k in range(n):
        if cl[t - k] > H:
            H = cl[t - k]
    if not H > 0:
        return float("nan")
    # one-bar returns j = t-vp+1 .. t
    rets = []
    for k in range(vp):
        j = t - k
        prev = cl[j - 1]
        if not prev > 0:
            return float("nan")
        rets.append(cl[j] / prev - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for r in rets:
        var = var + (r - m) * (r - m)
    s = math.sqrt(var / (len(rets) - 1))
    depth = H - cl[t]
    if depth < 0:
        depth = 0.0
    return depth / H * 100.0 * s
