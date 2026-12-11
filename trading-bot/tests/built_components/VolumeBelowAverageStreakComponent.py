"""Spec of VolumeBelowAverageStreakComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'VolumeBelowAverageStreakComponent'
SETTINGS = [{}, {"period": 20, "exclude_current": 0, "max_bars": 60}]


def hand(df, params):
    period = int(params.get("period", 20))
    ex = int(params.get("exclude_current", 0))
    max_bars = int(params.get("max_bars", 60))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    first = t - (max_bars + period - 1 + ex) + 1
    for j in range(first, t + 1):
        if v[j] != v[j]:
            return float("nan")
    n = 0
    i = t
    while n < max_bars:
        if ex == 0:
            lo, hi = i - period + 1, i
        else:
            lo, hi = i - period, i - 1
        total = 0.0
        for j in range(lo, hi + 1):
            total = total + v[j]
        mean = total / period
        if v[i] < mean:
            n = n + 1
            i = i - 1
        else:
            break
    return float(n)
