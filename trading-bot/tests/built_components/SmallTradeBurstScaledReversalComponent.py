"""Spec of SmallTradeBurstScaledReversalComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'SmallTradeBurstScaledReversalComponent'
SETTINGS = [{}, {"vol_period": 30, "count_period": 30, "size_period": 30}]


def hand(df, params):
    import math
    vp = int(params.get("vol_period", 30))
    cp = int(params.get("count_period", 30))
    sp = int(params.get("size_period", 30))
    if "trade_count" not in df.columns:
        return float("nan")
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    n = [float(x) for x in list(df["trade_count"])]
    t = len(c) - 1

    # one-bar returns ending at t, vp of them
    closes = [c[t - vp + k] for k in range(vp + 1)]
    for x in closes:
        if x != x or not x > 0:
            return float("nan")
    rets = []
    for k in range(1, vp + 1):
        rets.append(closes[k] / closes[k - 1] - 1.0)
    mean_r = sum(rets) / vp
    var = 0.0
    for x in rets:
        var += (x - mean_r) ** 2
    s = math.sqrt(var / (vp - 1))

    # trade count today against its prior cp-bar mean (bar t excluded)
    cbase = [n[t - k] for k in range(1, cp + 1)]
    # average trade size today against the size over the last sp bars (bar t included)
    vs = [v[t - k] for k in range(sp)]
    ns = [n[t - k] for k in range(sp)]
    for x in [n[t]] + cbase + vs + ns:
        if x != x:
            return float("nan")
    cmean = sum(cbase) / cp
    tv = sum(vs)
    tn = sum(ns)
    if not cmean > 0 or not n[t] > 0 or not tv > 0 or not tn > 0:
        return float("nan")
    count_ratio = n[t] / cmean
    size_ratio = (v[t] / n[t]) / (tv / tn) - 1.0

    move = -(c[t] / c[t - 1] - 1.0) / s if s > 0 else 0.0
    return move * max(0.0, count_ratio - 1.0) * max(0.0, -size_ratio)
