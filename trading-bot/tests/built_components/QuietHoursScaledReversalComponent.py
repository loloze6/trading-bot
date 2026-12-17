"""Spec of QuietHoursScaledReversalComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'QuietHoursScaledReversalComponent'
SETTINGS = [{}, {"period": 4, "window": 720, "days": 30, "step": 24}]


def hand(df, params):
    P = int(params.get("period", 4))
    W = int(params.get("window", 720))
    D = int(params.get("days", 30))
    S = int(params.get("step", 24))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    # closes used: t-W-P+1 .. t
    for i in range(t - W - P + 1, t + 1):
        if c[i] != c[i] or not c[i] > 0:
            return float("nan")
    total = 0.0
    for i in range(t - W + 1, t + 1):
        total += abs(c[i] / c[i - P] - 1.0)
    m = total / W
    R = c[t] / c[t - P] - 1.0
    # base: bars t-S*D-P+1 .. t-P
    bsum = 0.0
    for i in range(t - S * D - P + 1, t - P + 1):
        if v[i] != v[i]:
            return float("nan")
        bsum += v[i]
    vb = bsum / (S * D)
    # slot: same P clock hours on each prior day
    ssum = 0.0
    cnt = 0
    for k in range(1, D + 1):
        for j in range(P):
            ssum += v[t - S * k - j]
            cnt += 1
    vs = ssum / cnt
    if not vb > 0 or not vs > 0:
        return float("nan")
    if m == 0:
        return 0.0
    return -(R / m) * vb / vs
