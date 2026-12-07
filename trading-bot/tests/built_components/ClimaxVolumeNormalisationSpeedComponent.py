"""Spec of ClimaxVolumeNormalisationSpeedComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ClimaxVolumeNormalisationSpeedComponent'
SETTINGS = [{}, {"window": 4, "base_period": 20, "multiple": 2.0}, {"window": 4, "base_period": 20, "multiple": 2.0, "form": "log_slope", "hold": 1}]


def hand(df, params):
    import math
    w = int(params.get("window", 4))
    b = int(params.get("base_period", 20))
    mult = float(params.get("multiple", 2.0))
    form = params.get("form", "inverse_bars")
    hold = int(params.get("hold", 0))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    for i in range(t - w - b, t + 1):
        if v[i] != v[i]:
            return float("nan")

    def prior_mean(i):
        s = 0.0
        for q in range(i - b, i):
            s = s + v[q]
        return s / b

    base = {}
    for i in range(t - w, t + 1):
        m = prior_mean(i)
        if not m > 0:
            return float("nan")
        base[i] = m
    if hold == 1:
        c = [float(x) for x in list(df["close"])]
        lo = [float(x) for x in list(df["low"])]
        for i in range(t - w + 1, t + 1):
            if c[i] != c[i]:
                return float("nan")
        for i in range(t - w, t):
            if lo[i] != lo[i]:
                return float("nan")
    # climax: largest ratio among t-w .. t-1, the most recent on a tie
    j = t - 1
    for cand in range(t - 1, t - w - 1, -1):
        if v[cand] / base[cand] > v[j] / base[j]:
            j = cand
    rj = v[j] / base[j]
    if rj < mult:
        return 0.0
    if hold == 1:
        lowest = c[j + 1]
        for i in range(j + 1, t + 1):
            if c[i] < lowest:
                lowest = c[i]
        if lowest < lo[j]:
            return 0.0
    k = -1
    for i in range(j + 1, t + 1):
        if v[i] <= base[i]:
            k = i
            break
    if k < 0:
        return 0.0
    d = k - j
    if form == "log_slope":
        if not v[j] > 0 or not v[k] > 0:
            return float("nan")
        return (math.log(rj) - math.log(v[k] / base[k])) / d
    return 1.0 / (1.0 + d)
