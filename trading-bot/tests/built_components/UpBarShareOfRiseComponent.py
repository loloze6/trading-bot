"""Spec of UpBarShareOfRiseComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'UpBarShareOfRiseComponent'
SETTINGS = [{}, {"period": 6}, {"period": 10, "gate": "none", "form": "share", "side": "down", "source": "high"}]


def hand(df, params):
    period = int(params.get("period", 6))
    gate = params.get("gate", "rise")
    form = params.get("form", "share")
    long_period = params.get("long_period", None)
    source = params.get("source", "close")
    side = params.get("side", "up")
    xs = [float(v) for v in list(df[source])]
    t = len(xs) - 1
    need = (int(long_period) if long_period is not None else period) + 1
    for k in range(need):
        val = xs[t - k]
        if val != val:
            return float("nan")

    def moves(i):
        if side == "up":
            return xs[i] > xs[i - 1]
        return xs[i] < xs[i - 1]

    def share(p):
        count = 0
        for i in range(t - p + 1, t + 1):
            if moves(i):
                count = count + 1
        return count / p

    u = share(period)
    if gate == "rise":
        if xs[t] > xs[t - period]:
            return u
        return 0.0
    if long_period is not None:
        return u - share(int(long_period))
    if form == "centred":
        return u - 0.5
    return u
