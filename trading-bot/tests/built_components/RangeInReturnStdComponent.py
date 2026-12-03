"""Spec of RangeInReturnStdComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'RangeInReturnStdComponent'
SETTINGS = [{}, {"vol_period": 30}, {"period": 3, "vol_period": 20}]


def hand(df, params):
    import math
    p = int(params.get("period", 1))
    n = int(params.get("vol_period", 30))
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    # stretch over bars t-p+1 .. t
    hs = [h[t - k] for k in range(p)]
    ls = [l[t - k] for k in range(p)]
    # closes t-n .. t give the n returns ending at t
    cs = [c[t - n + k] for k in range(n + 1)]
    for x in hs + ls + cs:
        if x != x:
            return float("nan")
    for x in cs:
        if not x > 0:
            return float("nan")
    top = hs[0]
    for x in hs:
        if x > top:
            top = x
    bottom = ls[0]
    for x in ls:
        if x < bottom:
            bottom = x
    rets = []
    for k in range(1, n + 1):
        rets.append(cs[k] / cs[k - 1] - 1.0)
    total = 0.0
    for r in rets:
        total = total + r
    mean = total / len(rets)
    ss = 0.0
    for r in rets:
        ss = ss + (r - mean) * (r - mean)
    s = math.sqrt(ss / (len(rets) - 1))
    if not s > 0:
        return 0.0
    return (top - bottom) / c[t] / s
