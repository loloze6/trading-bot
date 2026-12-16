"""Spec of BelowAverageAgitatedAgeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BelowAverageAgitatedAgeComponent'
SETTINGS = [{}, {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 19}, {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 0, "trend_side": "above", "swing_side": "calm"}]


def hand(df, params):
    import math
    period = int(params.get("period", 200))
    vp = int(params.get("vol_period", 90))
    L = int(params.get("lookback_period", 365))
    mb = int(params.get("max_bars", 365))
    off = float(params.get("offset", 0))
    ts = params.get("trend_side", "below")
    ss = params.get("swing_side", "agitated")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(period + mb - 1, vp + L + mb)
    for x in c[t - need + 1:]:
        if x != x or x <= 0:
            return float("nan")

    def on_trend(i):
        total = 0.0
        for k in range(i - period + 1, i + 1):
            total += c[k]
        m = total / period
        return c[i] > m if ts == "above" else c[i] < m

    cache = {}

    def swing(j):
        if j in cache:
            return cache[j]
        rets = []
        for k in range(j - vp + 1, j + 1):
            rets.append((c[k] - c[k - 1]) / c[k])
        m = sum(rets) / vp
        var = 0.0
        for x in rets:
            var += (x - m) ** 2
        v = math.sqrt(var / (vp - 1))
        cache[j] = v
        return v

    def on_swing(i):
        si = swing(i)
        cnt = 0
        for u in range(i - L, i + 1):
            if swing(u) <= si:
                cnt += 1
        share = cnt / (L + 1)
        return share > 0.5 if ss == "agitated" else share <= 0.5

    n_trend = 0
    while n_trend < mb and on_trend(t - n_trend):
        n_trend += 1
    n_swing = 0
    while n_swing < mb and on_swing(t - n_swing):
        n_swing += 1
    if n_trend > 0 and n_swing > 0:
        return float(min(n_trend, n_swing) - off)
    return 0.0
