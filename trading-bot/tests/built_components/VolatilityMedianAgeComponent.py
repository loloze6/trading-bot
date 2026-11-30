"""Spec of VolatilityMedianAgeComponent for the standard checks (component_harness.py), written by the components step
(B23, the regime's agitation): its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'VolatilityMedianAgeComponent'
SETTINGS = [{}, {"vol_period": 10, "lookback_period": 30, "max_bars": 5}]


def hand(df, params):
    v = int(params.get("vol_period", 90))
    L = int(params.get("lookback_period", 365))
    m = int(params.get("max_bars", 20))
    c = [float(x) for x in list(df["close"])][-(v + L + m):]
    for x in c:
        if x != x:
            return float("nan")

    def swing(i):
        r = [(c[k] - c[k - 1]) / c[k] for k in range(i - v + 1, i + 1)]
        mu = sum(r) / v
        return (sum((x - mu) ** 2 for x in r) / (v - 1)) ** 0.5

    def up(i):
        s = swing(i)
        w = [swing(j) for j in range(i - L, i + 1)]
        return sum(1 for x in w if x <= s) / len(w) > 0.5

    last = len(c) - 1
    side = up(last)
    n = 1
    while n < m and up(last - n) == side:
        n += 1
    return float(n) if side else float(-n)
