"""Spec of QuietHourLogReturnComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'QuietHourLogReturnComponent'
SETTINGS = [{}, {"days": 30, "step": 24}]


def hand(df, params):
    import math
    D = int(params.get("days", 30))
    S = int(params.get("step", 24))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    base_vols = [v[t - i] for i in range(D * S)]
    closes = [c[t - i] for i in range(S + 1)]
    for x in base_vols + closes:
        if x != x:
            return float("nan")
    for x in closes:
        if not x > 0:
            return float("nan")
    total_v = 0.0
    for x in base_vols:
        total_v = total_v + x
    base = total_v / len(base_vols)
    if not base > 0:
        return float("nan")
    # profile of the slot of bar t-k, k = 0 .. S-1: same slot every S bars, D days back
    prof = []
    for k in range(S):
        s = 0.0
        for m in range(D):
            s = s + v[t - k - S * m]
        prof.append((s / D) / base)
    srt = sorted(prof)
    if S % 2 == 1:
        med = srt[S // 2]
    else:
        med = (srt[S // 2 - 1] + srt[S // 2]) / 2.0
    total = 0.0
    for k in range(S):
        if prof[k] < med:
            total = total + math.log(c[t - k] / c[t - k - 1])
    return total
