"""Spec of EfficiencyWeightedReturnComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'EfficiencyWeightedReturnComponent'
SETTINGS = [{}, {"period": 28}]


def hand(df, params):
    n = int(params.get("period", 28))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    window = c[t - n:t + 1]
    for x in window:
        if x != x:
            return float("nan")
    start = c[t - n]
    end = c[t]
    if not start > 0:
        return float("nan")
    ret = end / start - 1.0
    path = 0.0
    for j in range(t - n + 1, t + 1):
        path = path + abs(c[j] - c[j - 1])
    if path > 0:
        er = abs(end - start) / path
    else:
        er = 0.0
    return ret * er
