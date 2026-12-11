"""Spec of UpCloseStreakLengthComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'UpCloseStreakLengthComponent'
SETTINGS = [{}, {"max_bars": 30}, {"base": "mean_streak", "base_window": 365}, {"base": "rank", "base_window": 365}, {"side": "down"}, {"side": "down", "source": "high"}, {"max_bars": 30, "side": "down", "source": "high", "lag": 1}]


def hand(df, params):
    max_bars = int(params.get("max_bars", 30))
    base = params.get("base", "none")
    bw = int(params.get("base_window", 365))
    side = params.get("side", "up")
    source = params.get("source", "close")
    lag = int(params.get("lag", 0))
    x = [float(v) for v in list(df[source])]
    e = len(x) - 1 - lag
    if base == "none":
        first = e - max_bars
    else:
        first = e - max(max_bars, bw)
    for i in range(first, e + 1):
        if x[i] != x[i]:
            return float("nan")

    def moves(i):
        if side == "up":
            return x[i] > x[i - 1]
        return x[i] < x[i - 1]

    # current run ending at bar e
    n = 0
    i = e
    while n < max_bars and moves(i):
        n = n + 1
        i = i - 1
    if n == 0 or base == "none":
        return float(n)

    # completed streaks inside bars e-bw+1 .. e
    lo = e - bw + 1
    lengths = []
    i = lo
    while i <= e:
        if moves(i):
            a = i
            while i <= e and moves(i):
                i = i + 1
            b = i - 1
            before_ok = (a - 1 >= lo) and not moves(a - 1)
            after_ok = (b + 1 <= e) and not moves(b + 1)
            if before_ok and after_ok:
                lengths.append(b - a + 1)
        else:
            i = i + 1
    if len(lengths) == 0:
        return float("nan")
    if base == "mean_streak":
        total = 0
        for L in lengths:
            total = total + L
        return n / (total / len(lengths))
    count = 0
    for L in lengths:
        if L <= n:
            count = count + 1
    return count / len(lengths)
