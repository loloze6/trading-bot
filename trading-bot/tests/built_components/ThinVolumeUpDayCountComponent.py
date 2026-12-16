"""Spec of ThinVolumeUpDayCountComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ThinVolumeUpDayCountComponent'
SETTINGS = [{}, {"window": 5, "base_period": 30}]


def hand(df, params):
    w = int(params.get("window", 5))
    p = int(params.get("base_period", 30))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    # values read: closes t-w .. t, volumes t-w-p+1 .. t
    for k in range(t - w, t + 1):
        if c[k] != c[k]:
            return float("nan")
    for k in range(t - w - p + 1, t + 1):
        if v[k] != v[k]:
            return float("nan")
    count = 0
    for i in range(t - w + 1, t + 1):
        total = 0.0
        for j in range(i - p, i):
            total = total + v[j]
        mean = total / p
        up = c[i] > c[i - 1]
        thin = v[i] < mean
        if up and thin:
            count = count + 1
    return float(count)
