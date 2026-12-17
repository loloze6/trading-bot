"""Spec of LaggedFallToSlideRatioComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LaggedFallToSlideRatioComponent'
SETTINGS = [{}, {"lag": 2, "vol_period": 20}]


def hand(df, params):
    import math
    lag = int(params.get("lag", 2))
    vp = int(params.get("vol_period", 20))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    e = t - lag
    used = c[e - vp:t + 1]
    for x in used:
        if x != x or not x > 0:
            return float("nan")
    rets = []
    for j in range(e - vp + 1, e + 1):
        rets.append(c[j] / c[j - 1] - 1.0)
    mean = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var = var + (x - mean) ** 2
    var = var / (len(rets) - 1)
    s = math.sqrt(var)
    if not s > 0:
        return 0.0
    r_e = c[e] / c[e - 1] - 1.0
    fall = -r_e / s if r_e < 0 else 0.0
    drop = c[e] - c[t]
    slide = drop / c[e] / s if drop > 0 else 0.0
    return fall / (1.0 + slide)
