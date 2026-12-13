"""Spec of BarsSinceLargestVolumeRangeMultipleComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BarsSinceLargestVolumeRangeMultipleComponent'
SETTINGS = [{}, {"window": 60, "base_period": 90}]


def hand(df, params):
    w = int(params.get("window", 60))
    b = int(params.get("base_period", 90))
    v = [float(x) for x in list(df["volume"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(v) - 1
    first = t - w - b + 2
    for k in range(first, t + 1):
        if v[k] != v[k] or h[k] != h[k] or l[k] != l[k]:
            return float("nan")
    best = None
    best_bar = None
    i = t - w + 1
    while i <= t:
        vs = 0.0
        rs = 0.0
        for k in range(i - b + 1, i + 1):
            vs = vs + v[k]
            rs = rs + (h[k] - l[k])
        vmean = vs / b
        rmean = rs / b
        if not vmean > 0:
            return float("nan")
        if rmean > 0:
            rfac = (h[i] - l[i]) / rmean
        else:
            rfac = 0.0
        size = (v[i] / vmean) * rfac
        if best is None or size >= best:
            best = size
            best_bar = i
        i = i + 1
    return float(t - best_bar)
