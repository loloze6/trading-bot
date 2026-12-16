"""Spec of VolumeWeightedMinusMeanReturnComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'VolumeWeightedMinusMeanReturnComponent'
SETTINGS = [{}, {"period": 10}]


def hand(df, params):
    n = int(params.get("period", 10))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    rets = []
    vols = []
    for i in range(t - n + 1, t + 1):
        a = c[i - 1]
        b = c[i]
        w = v[i]
        if a != a or b != b or w != w:
            return float("nan")
        if not a > 0 or not b > 0:
            return float("nan")
        rets.append(b / a - 1.0)
        vols.append(w)
    total_v = 0.0
    weighted = 0.0
    plain = 0.0
    for k in range(n):
        total_v = total_v + vols[k]
        weighted = weighted + rets[k] * vols[k]
        plain = plain + rets[k]
    if not total_v > 0:
        return float("nan")
    return weighted / total_v - plain / n
