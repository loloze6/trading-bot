"""Direction 13: does the last bar's move go on in the first minute after its close?   DELAY_CACHE=DIR VENV_PYTHON -W ignore delay/first_minute.py
Written before the result (2026-12-24): a measure, 0 variant. Every hour of the 25 coins (Binance; Kraken's mark beside from 2022-03), way = the move of the bar that ends then (1 h; at 00, 04... also the last 4 h), and only the
fifth of the bars that moved most (of the coin, over its past 720 bars) beside. Move in that way over minutes 0-1, 1-5, 5-60 after the close, bps; and, to compare, after the same bar ending at half past the hour, where fewer
traders act. t on day averages. EXPECTED: 0.5 to 2 bps, more after large bars and at 4-hour closes, nothing at half past.
Why this can't leak: closed bars; prices of later minutes only measure."""
import sys, json
from bot import *
def go(src, L, off, large):
    out = {}
    for c in F.COINS:
        f = F.CACHE / src / f"{c}.npy"
        if not f.exists(): continue
        P = np.load(f, mmap_mode="r"); m = np.arange(max(L, 60) + off, len(P) - 61, L); a, b = P[m - L], P[m]; r = b / a - 1; ok = np.isfinite(r) & (r != 0) & np.isfinite(P[m + 60])
        if large: s = pd.Series(np.abs(r)); ok &= (s >= s.rolling(720, min_periods=200).quantile(.8).shift(1)).to_numpy()
        w = np.sign(r); out[c] = pd.DataFrame({"m": m, "1": w * (P[m + 1] / b - 1), "2": w * (P[m + 5] / P[m + 1] - 1), "3": w * (P[m + 60] / P[m + 5] - 1)})[ok]
    x = pd.concat(out); d = (F.START + pd.to_timedelta(x.m.to_numpy(), unit="min")).normalize(); res = {}
    for n, a, z in (("to 2021", 2017, 2021), ("2022 to 2024", 2022, 2024)):
        k = (d.year >= a) & (d.year <= z)
        if k.sum() < 1000: continue
        g = x[k].groupby(d[k])[["1", "2", "3"]].mean(); res[n] = {"cases": int(k.sum()), **{lab: [round(1e4 * float(x[k][q].mean()), 2), round(float(g[q].mean() / g[q].std() * len(g) ** .5), 1)] for lab, q in (("0-1 min", "1"), ("1-5", "2"), ("5-60", "3"))}}
    return res
if __name__ == "__main__":
    O = {}
    for src in ("spot", "mark"):
        for L, off, n in ((60, 0, "1 h bar, on the hour"), (60, 30, "1 h bar, at half past"), (240, 0, "4 h bar, on the hour"), (240, 30, "4 h bar, at half past")):
            for large in (0, 1): O[f"{src}, {n}{', large' if large else ''}"] = r = go(src, L, off, large); print(f"{src}, {n}{', large' if large else ''}", json.dumps(r), flush=True)
    (HERE / "first_minute.json").write_text(json.dumps(O, indent=1) + "\n")
