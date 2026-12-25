"""The one reader of the daily tables of /root/later (perp.pkl, spot.pkl) with three things mended that are nobody's gain or loss: a coin EXCHANGED for another number of coins, a NAME given to another coin, a name that ended at a dust price.   VENV_PYTHON -W ignore later/exchanges.py   -> prints every return after two days or more without a price
Found on 2026-12-25 (dig 19). The proof of an exchange: trading stopped 3 days or more and started again at exactly 10, 100 or 1,000 times the last price (or a part), read on the hours. BNX's perpetual started at 0.0165 of its last price, on the day its spot started at 0.01.
The rule that finds others: any return after 2 days or more without a price, at a price over 1.25 times away, that is not listed here, STOPS the reader.
Why this can't leak: only the units of past prices change, or a column's name; no price is chosen."""
import pandas as pd; from pathlib import Path
EXCHANGED = {"spot": {"COCOSUSDT": ("2021-01-23", 1000.), "BTCSTUSDT": ("2021-03-19", .1), "DREPUSDT": ("2021-04-02", 100.), "SUNUSDT": ("2021-06-18", .001), "VIDTUSDT": ("2022-11-09", .1), "BNXUSDT": ("2023-02-22", .01), "QUICKUSDT": ("2023-07-21", .001), "STRAXUSDT": ("2024-03-28", .1)}, "perp": {"BNXUSDT": ("2023-02-22", .01)}}
RENAMED = {"spot": {"LUNAUSDT": "2022-05-31"}, "perp": {"PUMPUSDT": "2025-07-10", "LITUSDT": "2025-12-23"}}          # from that day the name is another coin's: the first one goes on as <name>OLDUSDT
ENDED = {"spot": {"VENUSDT": "2018-10-19"}, "perp": {}}                                                        # from that day only dust
SAME = {"spot": {"KEYUSDT", "CVCUSDT", "FTTUSDT"}, "perp": {"TLMUSDT", "MAVIAUSDT", "AERGOUSDT", "CTKUSDT", "CVCUSDT", "SLPUSDT", "AIAUSDT"}}      # the same coin listed again, or days missing in the files: the move is real
PRICES = ("open", "high", "low", "close")
def returns(C, days=2, step=1.25):
    out = []; at = pd.Series(range(len(C)), C.index)
    for c in C:
        x = C[c].dropna(); i = at[x.index].diff() - 1
        for d in i.index[i >= days]: k = float(x[d] / x.shift(1)[d]); out += [(c, d, int(i[d]), k)] if max(k, 1 / k) > step else []
    return out
def mend(x, kind):
    """x: {"close": day x coin, "value": ...}, all on the same days; `kind`: spot or perp."""
    x = {k: v[~v.index.duplicated()].asfreq("D").copy() for k, v in x.items()}
    for c, (d, k) in EXCHANGED[kind].items():
        for n in PRICES:
            if n in x and c in x[n]: x[n].loc[:pd.Timestamp(d) - pd.Timedelta("1D"), c] *= k
    for c, d in ENDED[kind].items():
        for n in x:
            if c in x[n]: x[n].loc[d:, c] = float("nan")
    for c, d in RENAMED[kind].items():
        for n in x:
            if c in x[n]: v = x[n][c]; x[n][c[:-4] + "OLDUSDT"] = v.where(v.index < d); x[n][c] = v.where(v.index >= d)
    C = x["close"]; gap = (C.ffill(limit=5).notna() & C.bfill(limit=5).notna() & C.isna()).sum(axis=1); assert gap.max() <= 5, f"{int(gap.max())} coins without a price on {gap.idxmax().date()}: days missing in the files (data.py holes)"
    odd = [r for r in returns(x["close"]) if r[0] not in SAME[kind] and (r[0], str(r[1].date())) not in {(c, d) for c, (d, _) in EXCHANGED[kind].items()}]; assert not odd, f"a price came back far away after days without one: an exchange, another coin? {odd[:5]}"
    return x
def funding(f):
    """Funding of the perpetuals, day x coin: a name given to another coin is cut in two there as well."""
    f = f.copy()
    for c, d in RENAMED["perp"].items():
        if c in f: v = f[c]; f[c[:-4] + "OLDUSDT"] = v.where(v.index < d); f[c] = v.where(v.index >= d)
    return f
def read(kind, folder="/root/later"):
    x = pd.read_pickle(Path(folder) / f"{kind}.pkl"); return funding(x) if kind == "funding" else mend(x, kind)
def test():
    ix = pd.date_range("2021-01-01", "2021-02-10"); c = pd.DataFrame({"COCOSUSDT": 1., "AUSDT": 5.}, ix); c.loc["2021-01-20":"2021-01-22", "COCOSUSDT"] = float("nan"); c.loc["2021-01-23":, "COCOSUSDT"] = 1000.; m = mend({"close": c, "value": pd.DataFrame(7., ix, c.columns)}, "spot"); assert (m["close"].COCOSUSDT.dropna() == 1000).all() and (m["value"] == 7).all().all() and c.COCOSUSDT.iloc[0] == 1
    c.loc["2021-01-20":"2021-01-22", "AUSDT"] = float("nan"); c.loc["2021-01-23":, "AUSDT"] = .5
    try: mend({"close": c}, "spot"); raise SystemExit("an unknown exchange went through")
    except AssertionError: print("tests: an exchange mended, an unknown one stops the reader: ok")
if __name__ == "__main__":
    test()
    for k in ("perp", "spot"):
        for f in ("/root/later", "/root/later/before"): x = pd.read_pickle(f"{f}/{k}.pkl"); print(k, f, *[f"{c} {d.date()} after {n} days x {r:.5g}" for c, d, n, r in returns(x["close"][~x["close"].index.duplicated()].asfreq("D"))], sep="\n   "); 
