"""Spec of LargestVolumeRatioInWindowComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LargestVolumeRatioInWindowComponent'
SETTINGS = [{}, {"window": 5, "base_period": 20}]


def hand(df, params):
    w = int(params.get("window", 5))
    b = int(params.get("base_period", 20))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    for j in range(t - w - b + 1, t + 1):
        if v[j] != v[j]:
            return float("nan")
    best = None
    for i in range(t - w + 1, t + 1):
        total = 0.0
        for j in range(i - b, i):
            total = total + v[j]
        mean = total / b
        if not mean > 0:
            return float("nan")
        r = v[i] / mean
        if best is None or r > best:
            best = r
    return best
