"""Spec of OpenRiseGivebackShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'OpenRiseGivebackShareComponent'
SETTINGS = [{}, {"side": "fall"}]


def hand(df, params):
    side = params.get("side", "rise")
    cap = params.get("cap", None)
    o = float(list(df["open"])[-1])
    c = float(list(df["close"])[-1])
    if side == "rise":
        h = float(list(df["high"])[-1])
        if o != o or h != h or c != c:
            return float("nan")
        # share of the rise above the open given back by the close
        if h > o:
            x = (h - c) / (h - o)
        else:
            x = 0.0
    else:
        lo = float(list(df["low"])[-1])
        if o != o or lo != lo or c != c:
            return float("nan")
        # share of the fall below the open won back by the close
        if o > lo:
            x = (c - lo) / (o - lo)
        else:
            x = 0.0
    if cap is not None:
        cap = float(cap)
        if x > cap:
            x = cap
    return x
