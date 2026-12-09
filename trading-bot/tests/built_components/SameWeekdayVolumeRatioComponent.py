"""Spec of SameWeekdayVolumeRatioComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'SameWeekdayVolumeRatioComponent'
SETTINGS = [{}, {"weeks": 12, "step": 7}]


def hand(df, params):
    weeks = int(params.get("weeks", 12))
    step = int(params.get("step", 7))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    cur = v[t]
    if cur != cur:
        return float("nan")
    total = 0.0
    for k in range(1, weeks + 1):
        x = v[t - k * step]
        if x != x:
            return float("nan")
        total = total + x
    mean = total / weeks
    if not mean > 0:
        return float("nan")
    return cur / mean
