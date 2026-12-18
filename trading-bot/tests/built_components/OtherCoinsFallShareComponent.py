"""Spec of OtherCoinsFallShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'OtherCoinsFallShareComponent'
SETTINGS = [{}, {"period": 3}, {"side": "up", "coins": "all", "form": "centred"}, {"period": 3, "side": "up", "coins": "others", "form": "net"}]


def hand(df, params):
    import math
    p = int(params.get("period", 20))
    side = params.get("side", "down")
    coins = params.get("coins", "others")
    form = params.get("form", "share")
    names = [c for c in list(df.columns) if str(c).startswith("other_close_")]
    if coins == "all":
        names = ["close"] + names
    counted = 0
    rose = 0
    fell = 0
    for name in names:
        values = list(df[name])
        last = len(values) - 1
        try:
            now = float(values[last])
            then = float(values[last - p])
        except (TypeError, ValueError):
            continue
        if math.isnan(now) or math.isnan(then) or math.isinf(now) or math.isinf(then):
            continue
        counted += 1
        if now > then:
            rose += 1
        if now < then:
            fell += 1
    if counted == 0:
        return float("nan")
    if side == "up":
        mine, theirs = rose, fell
    else:
        mine, theirs = fell, rose
    if form == "net":
        return (mine - theirs) / counted
    if form == "centred":
        return mine / counted - 0.5
    return mine / counted
