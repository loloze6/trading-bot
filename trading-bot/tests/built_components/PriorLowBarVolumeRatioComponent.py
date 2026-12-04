"""Spec of PriorLowBarVolumeRatioComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'PriorLowBarVolumeRatioComponent'
SETTINGS = [{}, {"period": 30, "volume_period": 30}]


def hand(df, params):
    period = int(params.get("period", 30))
    vp = int(params.get("volume_period", 30))
    lows = [float(x) for x in list(df["low"])]
    vols = [float(x) for x in list(df["volume"])]
    t = len(lows) - 1
    # prior low over bars t-period .. t-1; the most recent bar on a tie
    j = None
    best = None
    for i in range(t - period, t):
        x = lows[i]
        if x != x:
            return float("nan")
        if best is None or x <= best:
            best = x
            j = i
    vj = vols[j]
    if vj != vj:
        return float("nan")
    total = 0.0
    for i in range(j - vp, j):
        v = vols[i]
        if v != v:
            return float("nan")
        total = total + v
    mean = total / vp
    if not mean > 0:
        return float("nan")
    return vj / mean
