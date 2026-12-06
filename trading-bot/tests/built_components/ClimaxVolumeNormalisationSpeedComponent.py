"""Spec of ClimaxVolumeNormalisationSpeedComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ClimaxVolumeNormalisationSpeedComponent'
SETTINGS = [{}, {"window": 4, "base_period": 20, "multiple": 2.0}]


def hand(df, params):
    w = int(params.get("window", 4))
    bp = int(params.get("base_period", 20))
    mult = float(params.get("multiple", 2.0))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    for i in range(t - w - bp, t + 1):
        if v[i] != v[i]:
            return float("nan")

    def prior_mean(i):
        s = 0.0
        for q in range(i - bp, i):
            s += v[q]
        return s / bp

    # climax bar: largest volume multiple among bars t-w .. t-1, most recent on a tie
    j = None
    best = None
    c = t - 1
    while c >= t - w:
        m = prior_mean(c)
        if not m > 0:
            return float("nan")
        r = v[c] / m
        if best is None or r > best:
            best = r
            j = c
        c -= 1
    if best < mult:
        return 0.0
    for k in range(j + 1, t + 1):
        m = prior_mean(k)
        if not m > 0:
            return float("nan")
        if v[k] <= m:
            return 1.0 / (1.0 + (k - j))
    return 0.0
