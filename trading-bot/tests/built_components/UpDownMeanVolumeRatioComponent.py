"""Spec of UpDownMeanVolumeRatioComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'UpDownMeanVolumeRatioComponent'
SETTINGS = [{}, {"period": 20, "form": "ratio"}, {"period": 20, "form": "log", "base": "usual", "base_period": 60}]


def hand(df, params):
    import math
    p = int(params.get("period", 20))
    form = params.get("form", "ratio")
    base = params.get("base", "none")
    bp = int(params.get("base_period", 60))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def lean(i):
        up_sum, up_n, dn_sum, dn_n = 0.0, 0, 0.0, 0
        k = i - p + 1
        while k <= i:
            if c[k] != c[k] or c[k - 1] != c[k - 1] or v[k] != v[k]:
                return float("nan")
            if c[k] > c[k - 1]:
                up_sum += v[k]
                up_n += 1
            elif c[k] < c[k - 1]:
                dn_sum += v[k]
                dn_n += 1
            k += 1
        if up_n == 0 or dn_n == 0:
            return float("nan")
        mu = up_sum / up_n
        md = dn_sum / dn_n
        if not (mu > 0 and md > 0):
            return float("nan")
        r = mu / md
        if form == "log":
            return math.log(r)
        if form == "centred":
            return r - 1.0
        return r

    now = lean(t)
    if base == "none":
        return now
    total = 0.0
    for j in range(1, bp + 1):
        x = lean(t - j)
        if x != x:
            return float("nan")
        total += x
    if now != now:
        return float("nan")
    return now - total / bp
