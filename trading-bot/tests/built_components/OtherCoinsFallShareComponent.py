"""Spec of OtherCoinsFallShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'OtherCoinsFallShareComponent'
SETTINGS = [{}, {"period": 3}, {"side": "up", "coins": "all", "form": "centred"}]


def hand(df, params):
    import math
    period = int(params.get("period", 20))
    side = params.get("side", "down")
    coins = params.get("coins", "others")
    form = params.get("form", "share")
    names = []
    if coins == "all":
        names.append("close")
    for c in list(df.columns):
        if str(c).startswith("other_close_"):
            names.append(c)
    t = len(df) - 1
    n_counted = 0
    n_moved = 0
    for name in names:
        col = list(df[name])
        try:
            a = float(col[t])
            b = float(col[t - period])
        except (TypeError, ValueError):
            continue
        if math.isnan(a) or math.isnan(b) or math.isinf(a) or math.isinf(b):
            continue
        n_counted = n_counted + 1
        if side == "up" and a > b:
            n_moved = n_moved + 1
        if side == "down" and a < b:
            n_moved = n_moved + 1
    if n_counted == 0:
        return float("nan")
    value = n_moved / n_counted
    if form == "centred":
        value = value - 0.5
    return value
