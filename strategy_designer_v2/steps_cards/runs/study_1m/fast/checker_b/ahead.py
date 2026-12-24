"""Doubt 1 of the second task: could one have the mark? Kraken Futures' own 1m candles, mark and trade, the 60 minutes after each hour T. VENV_PYTHON ahead.py mine|author
Written before the results. s = way of the change (+1 buys, -1 sells), one row a change of position and coin, by year. All in bps, + = against us.
 A. mark's own flight: s x (mark k minutes after T / mark at T - 1), k = 1, 5, 15: if the mark at T was already gone a minute later, it could not be had.
 B. the first minute with trades after T: its average of open, high, low, close against the mark at T, and against the mark of that SAME minute (what the book's sides cost); how many minutes it took.
 C. the last trade before T against the mark at T: how stale.
 D. who joins whom: when the last trade and the mark differ by 5 bps or more at T (all hours, not only ours), the part of the gap closed 15 minutes later by the trades and by the mark.
    If trades do all the walking, the mark was right (and quotes stood around it); if the mark walks back, the mark was wrong.
 E. the book valued at the mark, each change filled at: the mark at T; the mark 1, 5, 15 minutes later; the first minute with trades; that minute's worst price for us (high for buys, low for sells). 9.5 bps, funding.
    A mark is no trade: the mark later + 9.5 bps holds only if a quote stood within the slippage counted in 9.5 (fee 5, slippage 4.5). The first traded minute is a price somebody really had."""
from final_base import *
who = sys.argv[1]; pos = pd.read_pickle(D / f"final_pos_{who}.pkl"); MK = kraken("mark"); fu = funding(); H = len(IDX); C1 = D / "ahead.npz"
def coin(c):
    o = {}
    for kind in ("mark", "trade"):
        g = np.full((H * 60, 5), np.nan, "float32"); x = np.vstack([np.load(f) for f in glob.glob(f"/root/d/km/{kind}-{c}-*.npy")]); i = ((x[:, 0] - IDX[0].value // 10**9) // 60).astype(int); k = (i >= 0) & (i < len(g)); g[i[k]] = x[k, 1:]; o[kind] = g.reshape(H, 60, 5)
    m, t = o["mark"], o["trade"]; tr = t[..., 4] > 0; any_ = tr.any(1); first = np.where(any_, tr.argmax(1), 0); r = np.arange(H); f = t[r, first]
    out = {f"m{k}": m[:, k - 1, 3] for k in (1, 5, 15)}; out |= {"avg": f[:, :4].mean(1), "hi": f[:, 1], "lo": f[:, 2], "same": m[r, first, :4].mean(1), "wait": first.astype("float32")}
    for k in ("avg", "hi", "lo", "same", "wait"): out[k] = np.where(any_, out[k], np.nan)
    last = pd.Series(np.where(tr[:, ::-1].any(1), t[r, 59 - tr[:, ::-1].argmax(1), 3], np.nan)); out["last"] = last.shift(1).to_numpy()      # last trade of the hour before T
    a = tr[:, :15]; out["t15"] = np.where(a.any(1), t[r, 14 - a[:, ::-1].argmax(1), 3], np.nan); return out
if not C1.exists():
    r = Parallel(3)(delayed(coin)(c) for c in ALL); np.savez(C1, **{k: np.column_stack([x[k] for x in r]) for k in r[0]})
Z = {k: pd.DataFrame(v.astype(float), IDX, ALL) for k, v in np.load(C1).items()}; M = MK["close"]; live = M.notna(); q = pos.where(live, 0); d = q.diff().fillna(0); s = np.sign(d); y = IDX.year; Y = [2022, 2023, 2024, 2025, 2026]
def by(t, w=None):
    t = t.where(s != 0) if w is None else t.where(w); return {"all": round(float(np.nanmean(t.to_numpy())), 1), **{i: round(float(np.nanmean(t[y == i].to_numpy())), 1) for i in Y}}
b = lambda a, o: s * (a / o - 1) * 1e4
print(who, "changes", int((s != 0).to_numpy().sum()), "with minutes", int(((s != 0) & Z["m1"].notna()).to_numpy().sum()))
for k in (1, 5, 15): print(f"A. mark after {k} min against mark at T", by(b(Z[f"m{k}"], M)))
print("B. first traded minute against mark at T", by(b(Z["avg"], M)), "\n   against the mark of the same minute", by(b(Z["avg"], Z["same"])), "\n   minutes waited, average", by(Z["wait"]), "\n   share traded in the first 5 minutes, %", by((Z["wait"] < 5).astype(float).where(live & Z["m1"].notna()) * 100))
print("C. last trade before T against the mark", by(b(Z["last"], M))); print("   the same, whatever the side", by((Z["last"] / M - 1).abs() * 1e4))
g = np.log(Z["last"] / M); w = (g.abs() > 5e-4) & Z["t15"].notna() & Z["m15"].notna(); sg = np.sign(g)
for n, a in (("all", np.ones(H, bool)), *[(i, y == i) for i in Y]):
    k = w[a]; G = (sg * g)[a].where(k).stack().mean(); t = (-sg * np.log(Z["t15"] / Z["last"]))[a].where(k).stack().mean(); m = (sg * np.log(Z["m15"] / M))[a].where(k).stack().mean(); print("D.", n, "hours", int(k.to_numpy().sum()), "gap", round(G * 1e4, 1), "closed by trades", round(t / G, 2), "by the mark", round(m / G, 2))
n = live.sum(axis=1).replace(0, np.nan).ffill(); f = {"mark at T": M, **{f"mark {k} min later": Z[f"m{k}"] for k in (1, 5, 15)}, "first traded minute": Z["avg"], "its worst price": Z["hi"].where(d > 0, Z["lo"])}
for late in (0, 1):
    for name, px in f.items():
        p = q.shift(late).fillna(0); D_ = p.diff().fillna(0); px = Z["hi"].where(D_ > 0, Z["lo"]) if name == "its worst price" else px; extra = (D_ * (px / M - 1).fillna(0)).div(n, axis=0).sum(axis=1)
        o = []
        for c in (9.5, 15):
            dd, _ = judge(p, M.ffill(limit=6), live, fu, cost=c); e = extra.copy(); e = e.groupby(IDX.normalize()).sum().reindex(dd.index).fillna(0); z = dd - e; sh = lambda v: round(v.mean() / v.std() * 365.25 ** .5, 2); o.append((sh(z), {**{i: float(sh(z[str(i)])) for i in Y}, "t": round(float(z.mean() / z.std() * len(z) ** .5), 1), "from 2025": float(sh(z["2025":]))} if c == 9.5 else ""))
        print("E. late", late, name, "9.5:", *o[0], "| 15:", o[1][0])
