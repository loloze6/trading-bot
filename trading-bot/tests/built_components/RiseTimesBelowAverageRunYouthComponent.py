"""Spec of RiseTimesBelowAverageRunYouthComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'RiseTimesBelowAverageRunYouthComponent'
SETTINGS = [{}, {"rise_period": 5, "ma_period": 200, "min_run": 20, "max_bars": 365}, {"rise_period": 10, "ma_period": 200, "min_run": 20, "form": "signed"}]


def hand(df, params):
    rp = int(params.get("rise_period", 5))
    ma = int(params.get("ma_period", 200))
    mr = int(params.get("min_run", 20))
    mb = int(params.get("max_bars", 365))
    form = params.get("form", "rise")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(ma + mb - 1, rp + 1)
    for x in c[t - need + 1:]:
        if x != x or not x > 0:
            return float("nan")
    # length of the current run of closes below their own SMA, capped at mb
    n = 0
    i = t
    while n < mb:
        total = 0.0
        for j in range(i - ma + 1, i + 1):
            total = total + c[j]
        sma = total / ma
        if c[i] < sma:
            n = n + 1
            i = i - 1
        else:
            break
    r = c[t] / c[t - rp] - 1.0
    if form == "rise":
        if n < mr:
            return 0.0
        return max(0.0, r) * 100.0 / (1.0 + n - mr)
    a = n - mr if n > mr else 0
    return r * 100.0 / (1.0 + a)
