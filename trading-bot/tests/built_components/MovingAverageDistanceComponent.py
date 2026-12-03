"""Spec of MovingAverageDistanceComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'MovingAverageDistanceComponent'
SETTINGS = [{}, {"period": 20, "average": "sma", "base": "usual_moves", "vol_period": 20}, {"period": 200, "average": "sma", "base": "usual_moves", "vol_period": 30, "form": "proximity"}]


def hand(df, params):
    import math
    n = int(params.get("period", 50))
    avg = params.get("average", "sma")
    base = params.get("base", "percent")
    vp = int(params.get("vol_period", 20))
    form = params.get("form", "distance")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    if c[t] != c[t]:
        return float("nan")
    if avg == "sma":
        total = 0.0
        for k in range(n):
            x = c[t - k]
            if x != x:
                return float("nan")
            total += x
        ma = total / n
    else:
        alpha = 2.0 / (n + 1.0)
        ma = c[0]
        for i in range(1, len(c)):
            ma = alpha * c[i] + (1.0 - alpha) * ma
    if ma != ma or ma == 0:
        return float("nan")
    frac = (c[t] - ma) / ma
    if base == "percent":
        d = frac * 100.0
    else:
        rets = []
        for j in range(t - vp + 1, t + 1):
            a, b = c[j - 1], c[j]
            if a != a or b != b or a <= 0 or b <= 0:
                return float("nan")
            rets.append(b / a - 1.0)
        m = sum(rets) / len(rets)
        var = 0.0
        for r in rets:
            var += (r - m) ** 2
        s = math.sqrt(var / (len(rets) - 1))
        d = 0.0 if s == 0 else frac / s
    if form == "proximity":
        return 1.0 / (1.0 + max(0.0, d))
    return d
