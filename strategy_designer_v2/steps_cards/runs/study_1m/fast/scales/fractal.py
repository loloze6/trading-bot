"""Does a coin's price behave alike at every scale? A measure, not a strategy: it passes or fails no bar.
  VENV_PYTHON fractal.py      -> fractal.json (every cell) and share/fractal_table.md
RULES, written before any result (2026-12-24 Paris):
- Scales 15min, 1h, 4h, 1d. Lengths are counted in BARS, the same at each scale: the past move over N = 1, 4, 16 bars, the next one over M = 1, 4, 16 bars.
- Usual move: spread of the coin's last 100 bars. Past move x = move / (usual move x sqrt N), cut at +-5; next move y = move / (usual move x sqrt M), cut at +-10.
- Follow-through F = sum(x y) / sqrt(sum x2 sum y2), in %, all coins and bars together: + the move goes on, - it comes back. t: sums by block of max(1 day, M bars).
- Each cell three ways: at once; ONE BAR LATE (the next move starts a bar later: what remains is not the bounce of the last trade); and the coin's OWN part (x and y minus
  the average coin's; 4 coins or more), one bar late.
- Prices: Binance spot, 20 coins, from 2017-11 to 2021-12-31 (share/candles.py); Kraken spot (fast.panel) beside it for 1h, 4h, 1d.
- And the large moves: after a move of 1 to 2, 2 to 3, 3 or more usual moves over 1 bar, up and down apart, the next 1 and 4 bars, in bps, one bar late.
- "ALIKE" is said, for one venue, if at least 7 of the 9 cells (N, M) one bar late keep the same sign at the four scales. Expected: no; return at 15min and 1h, follow-through at 1d.
- 2017-2019 and 2020-2021 shown apart: a cell counts as stable if both have the same sign.
Any strategy later taken from this table counts the cells it was picked from among its variants (9 cells x 2 ways a scale).
Why this can't leak: only a measure; x uses bars to the close, y the bars after; nothing after 2021-12-31."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE / "share")]
import candles, fast
BARS = ["15min", "1h", "4h", "1d"]; L = [1, 4, 16]
def xy(C, N, M, late, own=False):
    r = C.pct_change(fill_method=None); u = r.rolling(100, min_periods=80).std(); u = u.where(u > 0)
    x = (C / C.shift(N) - 1) / (u * N ** .5); y = (C.shift(-M - late) / C.shift(-late) - 1) / (u * M ** .5)
    if own: k = (x.notna() & y.notna()); k = k & k.sum(axis=1).ge(4).to_numpy()[:, None]; x, y = (z.where(k).sub(z.where(k).mean(axis=1), axis=0) for z in (x, y))
    return x.clip(-5, 5), y.clip(-10, 10)
def cell(x, y, M, bar):
    k = x.notna() & y.notna(); x, y = x.where(k), y.where(k); p = (x * y).sum(axis=1); s = (float((x ** 2).sum().sum()) * float((y ** 2).sum().sum())) ** .5
    w = max(pd.Timedelta("1D"), pd.Timedelta(bar) * M); b = p.groupby(p.index.floor(w)).sum(); b = b[b != 0]; part = lambda q: float(p[q].sum())
    return {"F": round(100 * float(p.sum()) / s, 2), "t": round(float(b.mean() / b.std() * len(b) ** .5), 1), "stable": bool(np.sign(p[:"2019"].sum()) == np.sign(p["2020":].sum())), "cases": int(k.sum().sum())}
def large(C, bar):
    r = C.pct_change(fill_method=None); u = r.rolling(100, min_periods=80).std().shift(1); z = r / u; out = {}
    for a, b in ((1, 2), (2, 3), (3, 99)):
        for way in (1, -1):
            m = (z * way >= a) & (z * way < b); out[f"{'up' if way > 0 else 'down'} {a}" + (f" to {b}" if b < 99 else " or more")] = {}
            for M in (1, 4):
                y = way * (C.shift(-M - 1) / C.shift(-1) - 1).where(m); d = y.stack(); q = y.sum(axis=1).resample("D").sum(); q = q[q != 0]
                out[list(out)[-1]][M] = {"bps": round(1e4 * float(d.mean()), 1), "t": round(float(q.mean() / q.std() * len(q) ** .5), 1), "cases": len(d)}
    return out
if __name__ == "__main__":
    out = {}
    for v, src in (("Binance", candles.panel), ("Kraken", fast.panel)):
        for bar in BARS[v == "Kraken":]:
            C = src(bar)["close"]["2017-08":]; assert C.index[-1] < pd.Timestamp("2022-01-01"); o = out[f"{v} {bar}"] = {"large": large(C, bar)}
            for N in L:
                for M in L: o[f"{N}->{M}"] = {n: cell(*xy(C, N, M, l, own), M, bar) for n, l, own in (("at once", 0, False), ("late", 1, False), ("own, late", 1, True))}
            print(v, bar, C.shape, flush=True)
    (HERE / "fractal.json").write_text(json.dumps(out, indent=1) + "\n"); cells = [f"{N}->{M}" for N in L for M in L]
    T = ["# Does the move go on (+) or come back (-)? By scale, lengths in bars (`fractal.py`)", "", "F in %, t in brackets, * = same sign in 2017-2019 and 2020-2021. Days to 2021-12-31."]
    for n, title in (("at once", "At once"), ("late", "One bar late"), ("own, late", "The coin's own part (minus the average coin), one bar late")):
        T += ["", f"**{title}**", "", "| Past -> next, bars | " + " | ".join(out) + " |", "|---" * (len(out) + 1) + "|"] + [f"| {c} | " + " | ".join("{F:+.1f} ({t:+.1f}){s}".format(**o[c][n], s="*" if o[c][n]["stable"] else "") for o in out.values()) + " |" for c in cells]
    T += ["", "**After one large bar, one bar late: the next move in its direction, bps (t)**", "", "| The bar, in usual moves; next bars | " + " | ".join(out) + " |", "|---" * (len(out) + 1) + "|"]
    for k in next(iter(out.values()))["large"]:
        for M in (1, 4): T.append(f"| {k}; {M} | " + " | ".join("{bps:+.0f} ({t:+.1f})".format(**o["large"][k][M]) for o in out.values()) + " |")
    al = {v: sum(len({np.sign(o[c]["late"]["F"]) for k, o in out.items() if k.startswith(v)}) == 1 for c in cells) for v in ("Binance", "Kraken")}; T += ["", f"Cells with one sign at every scale, one bar late: Binance {al['Binance']} of 9 (four scales), Kraken {al['Kraken']} of 9 (three scales). ALIKE asks 7."]
    (HERE / "share/fractal_table.md").write_text("\n".join(T) + "\n"); print("\n".join(T))
