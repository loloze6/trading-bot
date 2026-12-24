"""Direction 13, last line (asked by the study session): what does SPREADING an order in equal parts over T minutes cost by the price's own move?   DELAY_CACHE=DIR STUDY_CACHE=DIR VENV_PYTHON -W ignore delay/spreading.py
Written before the result (2026-12-24, 02:05 Paris). A measure, 0 variant. Orders of bot.py ("sent": the net change of a coin's position), first part at the close, last part T minutes later, equal parts evenly spaced.
- Cost = average over the parts of (price at the part's minute / price at the close - 1) x the way of the order, a dollar traded, bps; t over days. Kraken's mark 2022-03 to 2024 (the price traded); Binance to 2021 and 2022-24 beside.
- 6 parts over T = 5, 15, 30, 60, 120, 240 minutes; then the most parts, one every 5 minutes, over the same T. The own push of the order on the book is NOT in it (capacity.py estimates that): this is the price of waiting only.
- FREE = cost under 1 bps, or its t under 2: said "not told from 0", with its upper end (cost + 2 errors), which is what must be compared with the push saved.
- Also the added swing: the spread between orders of (cost), bps: spreading adds noise even when free. EXPECTED: under 1 bps up to 60 minutes, 1 to 3 at 240.
- An hourly strategy may turn before 240 minutes: its parts not yet sent would be cancelled in life; here each order is spread to its end, which is the same money (sums are linear).
Why this can't leak: an execution measure on finished trades."""
from bot import *
T = [5, 15, 30, 60, 120, 240]
def go(book, src):
    out = []
    for c, (m, p) in book.items():
        f = F.CACHE / src / f"{c}.npy"
        if not f.exists(): continue
        P = np.load(f, mmap_mode="r"); o = np.diff(np.r_[0, p]); k = (np.abs(o) > 1e-9) & (m < len(P) - 241); m, o = m[k], o[k]; x0 = P[m]; ok = np.isfinite(x0) & np.isfinite(P[m + 240]); m, o, x0 = m[ok], o[ok], x0[ok]
        d = {"m": m, "o": o}
        for t in T:
            for lab, s in ((f"6 over {t}", np.round(np.linspace(0, t, 6)).astype(int)), (f"{t // 5 + 1} over {t}", np.arange(0, t + 1, 5))): d[lab] = np.mean([P[m + i] / x0 - 1 for i in s], axis=0)
        out.append(pd.DataFrame(d))
    x = pd.concat(out); x["day"] = (F.START + pd.to_timedelta(x.m.to_numpy(), unit="min")).normalize(); return x
if __name__ == "__main__":
    B, _ = books(); O = {}
    for src, lab, a, z in (("mark", "sent", 2022, 2024), ("spot", "sent", 2022, 2024), ("spot", "sent", 2018, 2021), ("mark", "1d", 2022, 2024), ("mark", "4h", 2022, 2024), ("mark", "1h", 2022, 2024)):
        x = go(B[lab], src); y = x.day.dt.year; x = x[(y >= a) & (y <= z)]; W = x.o.abs().sum(); w = x.o.abs().groupby(x.day).sum(); r = {}
        for k in [c for c in x if " over " in str(c)]:
            v = (x.o * x[k]).groupby(x.day).sum(); g = v.sum() / W; e = ((v - g * w) ** 2).sum() ** .5 / W; r[k] = {"cost, bps": round(1e4 * g, 2), "t": round(g / e, 1), "upper end": round(1e4 * (g + 2 * e), 2), "swing of one order, bps": round(1e4 * float(((x.o.abs() * (np.sign(x.o) * x[k] - g) ** 2).sum() / W) ** .5))}
        O[f"{src} {lab} {a}-{z}"] = r; print(src, lab, a, z, "orders", len(x), "|", "  ".join(f"{k}: {v['cost, bps']} (t {v['t']}, up to {v['upper end']}, swing {v['swing of one order, bps']})" for k, v in r.items()), flush=True)
    (HERE / "spreading.json").write_text(json.dumps(O, indent=1) + "\n")
