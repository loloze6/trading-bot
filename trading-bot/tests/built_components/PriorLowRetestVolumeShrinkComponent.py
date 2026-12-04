"""Spec of PriorLowRetestVolumeShrinkComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'PriorLowRetestVolumeShrinkComponent'
SETTINGS = [{}, {"period": 30, "band": 2.0}]


def hand(df, params):
    import math
    n = int(params.get("period", 30))
    band = float(params.get("band", 2.0))
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    vols = [float(x) for x in list(df["volume"])]
    t = len(closes) - 1
    c = closes[t]
    vt = vols[t]
    if c != c or vt != vt:
        return float("nan")
    # prior low over bars t-n .. t-1; the most recent bar wins a tie
    L = None
    j = None
    for i in range(t - n, t):
        x = lows[i]
        if x != x:
            return float("nan")
        if L is None or x <= L:
            L = x
            j = i
    vj = vols[j]
    if vj != vj:
        return float("nan")
    if not L > 0 or not vj > 0 or not vt > 0:
        return float("nan")
    if c < L * (1.0 - band / 100.0):
        return 0.0
    shrink = math.log(vj / vt)
    if shrink < 0:
        shrink = 0.0
    dist = abs(c - L) / L * 100.0
    return shrink * (1.0 / (1.0 + dist))
