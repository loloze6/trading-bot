"""Spec of AutocorrelationWeightedScaledReversalComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'AutocorrelationWeightedScaledReversalComponent'
SETTINGS = [{}, {"period": 60}]


def hand(df, params):
    import math
    n = int(params.get("period", 60))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    closes = [c[t - n + k] for k in range(n + 1)]
    for x in closes:
        if x != x:
            return float("nan")
        if not x > 0:
            return float("nan")
    rets = []
    for k in range(1, n + 1):
        rets.append(closes[k] / closes[k - 1] - 1.0)
    total = 0.0
    for x in rets:
        total = total + x
    mean = total / n
    ss = 0.0
    for x in rets:
        ss = ss + (x - mean) * (x - mean)
    if not ss > 0:
        return 0.0
    cov = 0.0
    for k in range(1, n):
        cov = cov + (rets[k - 1] - mean) * (rets[k] - mean)
    rho = cov / ss
    std = math.sqrt(ss / (n - 1))
    scaled = rets[-1] / std
    weight = -rho if rho < 0 else 0.0
    return -scaled * weight
