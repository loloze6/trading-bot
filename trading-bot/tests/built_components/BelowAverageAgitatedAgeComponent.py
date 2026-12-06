"""Spec of BelowAverageAgitatedAgeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BelowAverageAgitatedAgeComponent'
SETTINGS = [{}, {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 19}]


def hand(df, params):
    import math
    period = int(params.get("period", 200))
    vp = int(params.get("vol_period", 90))
    lb = int(params.get("lookback_period", 365))
    cap = int(params.get("max_bars", 365))
    offset = float(params.get("offset", 0))
    c = [float(x) for x in list(df["close"])]
    need = max(period + cap - 1, vp + lb + cap)
    c = c[-need:]
    for x in c:
        if x != x or not x > 0:
            return float("nan")
    t = len(c) - 1

    def ret(j):
        return (c[j] - c[j - 1]) / c[j]

    def swing(i):
        xs = [ret(j) for j in range(i - vp + 1, i + 1)]
        mu = sum(xs) / len(xs)
        ss = 0.0
        for x in xs:
            ss += (x - mu) * (x - mu)
        return math.sqrt(ss / (len(xs) - 1))

    def below(i):
        tot = 0.0
        for j in range(i - period + 1, i + 1):
            tot += c[j]
        return c[i] < tot / period

    def agitated(i):
        si = swing(i)
        count = 0
        for k in range(i - lb, i + 1):
            if swing(k) <= si:
                count += 1
        return count / (lb + 1) > 0.5

    n_trend = 0
    i = t
    while n_trend < cap and below(i):
        n_trend += 1
        i -= 1
    n_agit = 0
    i = t
    while n_agit < cap and agitated(i):
        n_agit += 1
        i -= 1
    if n_trend > 0 and n_agit > 0:
        return float(min(n_trend, n_agit) - offset)
    return 0.0
