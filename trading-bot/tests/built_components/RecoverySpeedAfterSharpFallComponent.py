"""Spec of RecoverySpeedAfterSharpFallComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'RecoverySpeedAfterSharpFallComponent'
SETTINGS = [{}, {"period": 10, "vol_period": 20, "k": 2.0}]


def hand(df, params):
    import math
    period = int(params.get("period", 10))
    vp = int(params.get("vol_period", 20))
    k = float(params.get("k", 2.0))
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    first = t - (period + vp)
    for idx in range(first, t + 1):
        x = closes[idx]
        if x != x or not x > 0:
            return float("nan")

    def ret(j):
        return closes[j] / closes[j - 1] - 1.0

    def std1(xs):
        mu = sum(xs) / len(xs)
        acc = 0.0
        for x in xs:
            acc += (x - mu) ** 2
        return math.sqrt(acc / (len(xs) - 1))

    i = t
    while i >= t - period + 1:
        prior = [ret(j) for j in range(i - vp, i)]
        s = std1(prior)
        ri = ret(i)
        if s > 0 and ri <= -k * s:
            d = t - i
            if d >= 1 and closes[t] >= closes[i - 1]:
                return (-ri / s) / d
            return 0.0
        i -= 1
    return 0.0
