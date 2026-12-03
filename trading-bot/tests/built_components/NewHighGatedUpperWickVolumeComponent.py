"""Spec of NewHighGatedUpperWickVolumeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'NewHighGatedUpperWickVolumeComponent'
SETTINGS = [{}, {"period": 20, "base_period": 20, "volume_period": 20}]


def hand(df, params):
    p = int(params.get("period", 20))
    bp = int(params.get("base_period", 20))
    vp = int(params.get("volume_period", 20))
    o = [float(x) for x in list(df["open"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    read = [h[t], o[t], c[t], v[t]]
    for k in range(1, p + 1):
        read.append(h[t - k])
    for k in range(1, bp + 1):
        read.append(h[t - k])
        read.append(l[t - k])
    for k in range(1, vp + 1):
        read.append(v[t - k])
    for x in read:
        if x != x:
            return float("nan")

    # prior mean volume (bars t-vp .. t-1)
    vsum = 0.0
    for k in range(1, vp + 1):
        vsum += v[t - k]
    vmean = vsum / vp
    if not vmean > 0:
        return float("nan")

    # new high gate: strictly above every prior high of bars t-p .. t-1
    prior_max = h[t - 1]
    for k in range(1, p + 1):
        if h[t - k] > prior_max:
            prior_max = h[t - k]
    if not h[t] > prior_max:
        return 0.0

    shadow = h[t] - (o[t] if o[t] > c[t] else c[t])

    # prior mean bar range (bars t-bp .. t-1)
    rsum = 0.0
    for k in range(1, bp + 1):
        rsum += h[t - k] - l[t - k]
    rmean = rsum / bp
    if not rmean > 0:
        return 0.0

    return (shadow / rmean) * (v[t] / vmean)
