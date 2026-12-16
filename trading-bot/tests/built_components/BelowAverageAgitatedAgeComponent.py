"""Spec of BelowAverageAgitatedAgeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BelowAverageAgitatedAgeComponent'
SETTINGS = [{}, {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 19}, {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 20, "trend_side": "above", "swing_side": "at_or_under", "form": "youth", "min_age": 14}]


def hand(df, params):
    import math
    P = int(params.get("period", 200))
    vp = int(params.get("vol_period", 90))
    L = int(params.get("lookback_period", 365))
    mb = int(params.get("max_bars", 365))
    offset = float(params.get("offset", 0))
    tside = params.get("trend_side", "below")
    sside = params.get("swing_side", "above")
    form = params.get("form", "age")
    min_age = float(params.get("min_age", 14))
    close = [float(x) for x in list(df["close"])]
    need = max(P + mb - 1, vp + L + mb)
    rows = close[len(close) - need:]
    for x in rows:
        if x != x or not x > 0:
            return float("nan")
    t = len(close) - 1

    def sma_at(i):
        total = 0.0
        for j in range(i - P + 1, i + 1):
            total += close[j]
        return total / P

    def ret(j):
        return (close[j] - close[j - 1]) / close[j]

    def swing(i):
        xs = [ret(j) for j in range(i - vp + 1, i + 1)]
        m = sum(xs) / len(xs)
        ss = 0.0
        for x in xs:
            ss += (x - m) * (x - m)
        return math.sqrt(ss / (len(xs) - 1))

    def above_median(i):
        si = swing(i)
        cnt = 0
        for k in range(i - L, i + 1):
            if swing(k) <= si:
                cnt += 1
        return cnt / (L + 1) > 0.5

    n_trend = 0
    i = t
    while n_trend < mb:
        m = sma_at(i)
        side_ok = close[i] > m if tside == "above" else close[i] < m
        if not side_ok:
            break
        n_trend += 1
        i -= 1

    n_swing = 0
    i = t
    while n_swing < mb:
        up = above_median(i)
        side_ok = up if sside == "above" else (not up)
        if not side_ok:
            break
        n_swing += 1
        i -= 1

    if n_trend == 0 or n_swing == 0:
        return 0.0
    age = min(n_trend, n_swing) - offset
    if form == "age":
        return float(age)
    if age < min_age:
        return 0.0
    return 1.0 / (1.0 + max(0.0, age - min_age) / min_age)
