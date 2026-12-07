"""Spec of VolatilityScaledReturnZScoreComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'VolatilityScaledReturnZScoreComponent'
SETTINGS = [{}, {"period": 20, "vol_period": 20, "z_window": 60}]


def hand(df, params):
    import math
    p = int(params.get("period", 20))
    vp = int(params.get("vol_period", 20))
    zw = int(params.get("z_window", 60))
    c = [float(v) for v in list(df["close"])]
    t = len(c) - 1
    need = zw + max(p, vp)
    rows = c[t - need + 1:]
    for v in rows:
        if v != v or not v > 0:
            return float("nan")

    def std1(xs):
        n = len(xs)
        mu = sum(xs) / n
        acc = 0.0
        for v in xs:
            acc += (v - mu) ** 2
        return math.sqrt(acc / (n - 1))

    def x_at(i):
        rets = []
        for j in range(i - vp + 1, i + 1):
            rets.append(c[j] / c[j - 1] - 1.0)
        s = std1(rets)
        if s == 0:
            return 0.0
        return (c[i] / c[i - p] - 1.0) / (s * math.sqrt(p))

    xs = [x_at(i) for i in range(t - zw + 1, t + 1)]
    mu = sum(xs) / len(xs)
    sd = std1(xs)
    if sd == 0:
        return 0.0
    return (xs[-1] - mu) / sd
