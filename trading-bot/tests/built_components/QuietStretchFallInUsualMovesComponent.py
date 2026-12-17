"""Spec of QuietStretchFallInUsualMovesComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'QuietStretchFallInUsualMovesComponent'
SETTINGS = [{}, {"days": 30, "step": 24, "vol_period": 168}]


def hand(df, params):
    import math
    days = int(params.get("days", 30))
    step = int(params.get("step", 24))
    vp = int(params.get("vol_period", 168))
    v = [float(x) for x in list(df["volume"])]
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for i in range(t - days * step + 1, t + 1):
        if v[i] != v[i]:
            return float("nan")
    for i in range(t - max(vp, step), t + 1):
        if c[i] != c[i] or not c[i] > 0:
            return float("nan")
    # slot mean of bar t-k, over that bar and the same slot on the previous days-1 days
    q = []
    for k in range(step):
        total = 0.0
        for m in range(days):
            total += v[t - k - step * m]
        q.append(total / days)
    srt = sorted(q)
    if step % 2 == 1:
        med = srt[step // 2]
    else:
        med = (srt[step // 2 - 1] + srt[step // 2]) / 2.0
    # the run of quiet bars ending at t
    n = 0
    while n < step and q[n] < med:
        n += 1
    # the usual one-bar move
    r = []
    for j in range(t - vp + 1, t + 1):
        r.append(c[j] / c[j - 1] - 1.0)
    mu = sum(r) / len(r)
    var = 0.0
    for x in r:
        var += (x - mu) ** 2
    s = math.sqrt(var / (len(r) - 1))
    if n == 0 or not s > 0:
        return 0.0
    fall = -(c[t] / c[t - n] - 1.0)
    if fall < 0:
        fall = 0.0
    return fall / s
