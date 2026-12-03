"""Spec of ScaledFallTimesPriorDeclineComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ScaledFallTimesPriorDeclineComponent'
SETTINGS = [{}, {"window": 20, "decline_period": 5}]


def hand(df, params):
    w = int(params.get("window", 20))
    d = int(params.get("decline_period", 5))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = w + d + 1
    for k in range(need):
        x = c[t - k]
        if x != x or not x > 0:
            return float("nan")
    # usual one-bar move: returns ending at t-w+1 .. t
    s1 = 0.0
    for j in range(t - w + 1, t + 1):
        s1 = s1 + abs(c[j] / c[j - 1] - 1.0)
    m = s1 / w
    # usual d-bar move: returns ending at t-w .. t-1
    sd = 0.0
    for i in range(t - w, t):
        sd = sd + abs(c[i] / c[i - d] - 1.0)
    u = sd / w
    day = c[t] / c[t - 1] - 1.0
    fall = -day if day < 0 else 0.0
    f = fall / m if m > 0 else 0.0
    pr = c[t - 1] / c[t - 1 - d] - 1.0
    prior = -pr if pr < 0 else 0.0
    p = prior / u if u > 0 else 0.0
    return f * (1.0 + p)
