"""Spec of MoveSignedTradeSizeRunExcessComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'MoveSignedTradeSizeRunExcessComponent'
SETTINGS = [{}, {"period": 30, "min_run": 3, "max_bars": 60, "return_period": 3}]


def hand(df, params):
    period = int(params.get("period", 30))
    min_run = int(params.get("min_run", 3))
    max_bars = int(params.get("max_bars", 60))
    rp = int(params.get("return_period", 3))
    if "trade_count" not in df.columns:
        return float("nan")
    vol = [float(x) for x in list(df["volume"])]
    cnt = [float(x) for x in list(df["trade_count"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    first = t - (max_bars + period - 1) + 1
    for i in range(first, t + 1):
        if vol[i] != vol[i] or cnt[i] != cnt[i] or not cnt[i] > 0:
            return float("nan")
    if cl[t] != cl[t] or cl[t - rp] != cl[t - rp] or not cl[t - rp] > 0:
        return float("nan")

    def avg_size(i):
        return vol[i] / cnt[i]

    n = 0
    total = 0.0
    i = t
    while n < max_bars:
        s = 0.0
        for j in range(i - period + 1, i + 1):
            s += avg_size(j)
        mean = s / period
        if not mean > 0:
            return float("nan")
        ratio = avg_size(i) / mean
        if ratio > 1.0:
            n += 1
            total += ratio - 1.0
            i -= 1
        else:
            break
    if n < min_run:
        return 0.0
    move = cl[t] / cl[t - rp] - 1.0
    if move > 0:
        return total
    if move < 0:
        return -total
    return 0.0
