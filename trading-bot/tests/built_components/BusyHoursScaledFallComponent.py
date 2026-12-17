"""Spec of BusyHoursScaledFallComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BusyHoursScaledFallComponent'
SETTINGS = [{}, {"period": 4, "window": 720, "days": 30, "step": 24}]


def hand(df, params):
    p = int(params.get("period", 4))
    w = int(params.get("window", 720))
    d = int(params.get("days", 30))
    s = int(params.get("step", 24))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    # closes used: bars t-w-p+1 .. t
    for i in range(t - w - p + 1, t + 1):
        x = c[i]
        if x != x or not x > 0:
            return float("nan")
    # volumes used: the base, bars t-s*d-p+1 .. t-p (the slots lie inside it)
    base_sum = 0.0
    base_n = 0
    for i in range(t - s * d - p + 1, t - p + 1):
        x = v[i]
        if x != x:
            return float("nan")
        base_sum += x
        base_n += 1
    vb = base_sum / base_n
    if not vb > 0:
        return float("nan")

    # usual move: mean abs p-bar return ending at each of the last w bars
    total = 0.0
    for i in range(t - w + 1, t + 1):
        total += abs(c[i] / c[i - p] - 1.0)
    m = total / w
    r = c[t] / c[t - p] - 1.0
    if m > 0:
        f = -r / m
        if f < 0:
            f = 0.0
    else:
        f = 0.0

    # slot bars: the move's p clock hours on each of the d prior days
    slot_sum = 0.0
    slot_n = 0
    for k in range(1, d + 1):
        for j in range(p):
            slot_sum += v[t - s * k - j]
            slot_n += 1
    vs = slot_sum / slot_n
    return f * vs / vb
