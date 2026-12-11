"""Spec of YouthWeightedDepthBelowHighComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'YouthWeightedDepthBelowHighComponent'
SETTINGS = [{}, {"period": 20, "max_bars": 20, "vol_period": 30}]


def hand(df, params):
    import math
    period = int(params.get("period", 20))
    max_bars = int(params.get("max_bars", 20))
    vol_period = int(params.get("vol_period", 30))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(period, vol_period + 1)
    rows = c[t - need + 1:]
    for x in rows:
        if x != x or not x > 0:
            return float("nan")
    # highest close of bars t-period+1 .. t, most recent on a tie
    H = None
    j = None
    for i in range(t - period + 1, t + 1):
        if H is None or c[i] >= H:
            H = c[i]
            j = i
    if not H > 0:
        return float("nan")
    k = t - j
    rets = []
    for i in range(t - vol_period + 1, t + 1):
        rets.append(c[i] / c[i - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var = var + (x - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if s == 0:
        return 0.0
    depth = max(0.0, H - c[t]) / H
    youth = max(0, max_bars - k) / float(max_bars)
    return depth / s * youth
