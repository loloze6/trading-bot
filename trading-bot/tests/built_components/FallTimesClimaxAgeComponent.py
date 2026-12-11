"""Spec of FallTimesClimaxAgeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'FallTimesClimaxAgeComponent'
SETTINGS = [{}, {"fall_period": 20, "window": 60, "base_period": 90}]


def hand(df, params):
    fp = int(params.get("fall_period", 20))
    w = int(params.get("window", 60))
    b = int(params.get("base_period", 90))
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    if c[t] != c[t] or c[t - fp] != c[t - fp]:
        return float("nan")
    first = t - w - b + 2
    for k in range(first, t + 1):
        if v[k] != v[k] or h[k] != h[k] or l[k] != l[k]:
            return float("nan")
    if not c[t - fp] > 0:
        return float("nan")
    best = None
    best_bar = None
    for i in range(t - w + 1, t + 1):
        sv = 0.0
        sr = 0.0
        for k in range(i - b + 1, i + 1):
            sv = sv + v[k]
            sr = sr + (h[k] - l[k])
        mean_v = sv / b
        mean_r = sr / b
        if not mean_v > 0:
            return float("nan")
        range_mult = (h[i] - l[i]) / mean_r if mean_r != 0 else 0.0
        score = (v[i] / mean_v) * range_mult
        if best is None or score >= best:
            best = score
            best_bar = i
    age = t - best_bar
    ret = c[t] / c[t - fp] - 1.0
    fall = -ret * 100.0 if ret < 0 else 0.0
    return fall * (1.0 + age)
