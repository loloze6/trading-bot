"""Twins: trying to break "a) twins" of big_gap.py (t 4.55, one hour late Sharpe 0.32).   VENV_PYTHON -W ignore twins/break_it.py
Written before the result (2026-12-24). The suspicion: coins worth a few satoshis, where one PRICE STEP is 1 % or more: the last trade jumps between the buyers' and the
sellers' price and "comes back" without anything to earn, and 9.5 bps is not what such a coin costs.
1. PRICE STEP of each coin, over the 30 days before each renewal: the smallest change between two hourly closes of the pair used / its middle price. Shown: the gain by step size.
2. The same rule, list = the 50 most traded among coins whose step is 5 bps or less (d), and 2 bps or less (e). Known before the renewal: no hindsight.
3. (f) the 25 coins the bot trades, on Binance's prices; (g) the same on fast.panel's (Kraken's), where they have 5 twins.
4 more VARIANTS: 77 in all, bar still t 3.3 (up to 100). THE CANDIDATE STANDS only if (d) passes the whole bar by itself: t 3.3, one hour late above 0, 3 years of 4;
and one hour late it must earn at least the 9.5 bps a dollar traded in (e) too. Otherwise "a)" is a bounce, and is said so, whatever its t.
EXPECTED: most of the gain is in the coarse coins; (d) falls under the bar."""
from big_gap import *
def steps(R):
    """The price step / price of each coin at each renewal, on the pair wide() uses that month."""
    u, b = (pd.read_pickle(CACHE / f"hourly_{q}.pkl")["close"] for q in ("USDT", "BTC")); out = {}
    for T in R:
        w = lambda x: x[(x.index >= T - pd.Timedelta("30D")) & (x.index < T)]; U, B = w(u), w(b); d = {}
        for c in set(U) | set(B):
            x = U[c] if c in U and U[c].notna().sum() > 360 else B[c] if c in B else None
            if x is None or x.notna().sum() < 360: continue
            x = x.dropna().astype(float); e = x.diff().abs(); e = e[e > x.median() * 3e-7]; d[c] = float(e.min() / x.median()) if len(e) else 1.
        out[T] = d
    return out
def restricted(C, V, R, ok):
    """twin_lists, after setting aside the coins not in ok[T]."""
    D, Vd = C.resample("D").last(), V.resample("D").sum(); out = {}
    for T in R:
        k = [c for c in C if c.split("_")[0] in ok[T]]; out.update(twin_lists(D[k], Vd[k], [T]) if len(k) >= 6 else {})
    return out
def run_one(j):
    if j == "g":
        C = fast.panel("1h")["close"]; V = pd.DataFrame(1., C.index, C.columns)
        ls = twin_lists(C.resample("D").last(), V.resample("D").sum(), renewals(C, 3, 1)); r, _ = money(C, positions(C, ls), "g) 25 coins, Kraken")
    else:
        C, V = data("wide"); R = renewals(C, 3, 1); st = steps(R)
        if j == "table":
            ls = twin_lists(C.resample("D").last(), V.resample("D").sum(), R)
            X = C.ffill(); r = X.pct_change(fill_method=None).fillna(0); own = positions(C, ls, hedge=None); rows = []
            for T, T1 in zip(R, R[1:] + [C.index[-1] + pd.Timedelta("1h")]):
                if T not in ls: continue
                for c in ls[T][0]:
                    p = own[c][(own.index >= T) & (own.index < T1)]
                    if not p.abs().sum(): continue
                    for late in (0, 1): h = own[c].shift(1 + late).fillna(0)[p.index]; rows.append((T, c, st[T].get(c.split("_")[0], np.nan) * 1e4, late, float((h * r[c][p.index]).sum()) * 1e4, float(h.diff().abs().fillna(h.abs()).sum())))
            q = pd.DataFrame(rows, columns="T c step late gain traded".split()); q["step of the price, bps"] = pd.cut(q.step, [0, 1, 2, 5, 10, 25, 100, 1e5]); g = q.groupby(["step of the price, bps", "late"], observed=True)[["gain", "traded"]].sum(); g["bps a dollar"] = g.gain / g.traded
            t = g.unstack("late").round(1); print("a coin's own side, before costs\n" + t.to_string(), flush=True); return {"by price step (own side): bps a dollar at once, one hour late, dollars traded": {str(k): [v[("bps a dollar", 0)], v[("bps a dollar", 1)], v[("traded", 0)]] for k, v in t.iterrows()}}
        ok = {T: {c for c, s in d.items() if s <= {"d": 5e-4, "e": 2e-4, "f": 9}[j] and (j != "f" or c in fast.COINS)} for T, d in st.items()}
        ls = restricted(C, V, R, ok); print(j, "coins in the list, by January:", {T.year: len(v[0]) for T, v in ls.items() if T.month == 1}, flush=True); r, _ = money(C, positions(C, ls), {"d": "d) step up to 5 bps", "e": "e) step up to 2 bps", "f": "f) 25 coins, Binance"}[j])
    print(json.dumps(r), flush=True); return r
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: (HERE / "break_it.json").write_text(json.dumps(list(ex.map(run_one, ["table", "d", "e", "f", "g"])), indent=1) + "\n")
