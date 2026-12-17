"""Spec of HourVolumeProfileComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'HourVolumeProfileComponent'
SETTINGS = [{}, {"days": 30, "step": 24, "lag": -1}]


def hand(df, params):
    days = int(params.get("days", 30))
    step = int(params.get("step", 24))
    lag = int(params.get("lag", -1))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    e = t - lag
    # the bars of the target hour on each of the last `days` days
    same = []
    for k in range(1, days + 1):
        same.append(v[e - step * k])
    # every bar of those days: from the oldest slot bar up to the bar before e
    base = []
    i = e - step * days
    while i <= e - 1:
        base.append(v[i])
        i = i + 1
    for x in base + same:
        if x != x:
            return float("nan")
    total = 0.0
    for x in base:
        total = total + x
    if not total > 0:
        return float("nan")
    s = 0.0
    for x in same:
        s = s + x
    return (s / len(same)) / (total / len(base))
