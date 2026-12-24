"""The recount and doubts 2, 3, 4 of the second task. VENV_PYTHON final_judge.py mine|author
Kraken trades: the first trade after the signal = the open of the next hour WITH volume on Kraken Futures; a change of position waits for such an hour."""
from final_base import *
who = sys.argv[1]; pos = pd.read_pickle(D / f"final_pos_{who}.pkl"); P = candles(); MK, TR = kraken("mark"), kraken("trade"); fu = funding(); bl = P["c"].notna() & (P["c"].notna().cumsum() >= 2160)
def wait(p, ok):
    p, ok = p.to_numpy(), ok.to_numpy(); o = np.zeros(p.shape); cur = np.zeros(p.shape[1])
    for i in range(len(p)): cur = np.where(ok[i], p[i], cur); o[i] = cur
    return pd.DataFrame(o, IDX, ALL)
tr = TR["vol"] > 0; op = TR["open"].where(tr); K = {"Kraken mark": (MK["close"].ffill(limit=6), MK["close"].notna(), None), "Binance closes": (P["c"].ffill(limit=6), bl, None),
    "Kraken last trade": (TR["close"].ffill(limit=48), TR["close"].notna(), None), "Kraken first trade after": (op.ffill(), op.ffill().notna() & TR["open"].notna(), tr)}
def go(n, p, **a): px, live, ok = K[n]; q = p.where(live, 0); return judge(q if ok is None else wait(q, ok), px, live, fu, **a)
ch = pos.diff().abs() > 0; al = TR["open"].notna(); y = IDX.year; print(who, "Kraken Futures hours without a trade, of 100, by year: all", {i: round(100 * float((~tr & al)[y == i].sum().sum() / al[y == i].sum().sum()), 1) for i in range(2022, 2027) if al[y == i].any().any()}, "at a change of position", {i: round(100 * float((~tr & al & ch)[y == i].sum().sum() / (al & ch)[y == i].sum().sum()), 1) for i in range(2022, 2027)})
for n in K:
    d, r = go(n, pos); r = clean(r); x = {f"{c} bps": float(go(n, pos, cost=c)[1]["sharpe"]) for c in (0, 12, 15)}; l = {f"late {k}": float(go(n, pos, late=k)[1]["sharpe"]) for k in (1, 2)}; e = (1 + d).cumprod(); print(f"\n{n}: {r}\n   {x} {l} worst fall {100 * (1 - (e / e.cummax()).min()):.0f} % from {d.index[0].date()}")
    s = lambda z: round(z.mean() / z.std() * 365.25 ** .5, 2); z = d["2025":]; g = go(n, pos, cost=0)[0]["2025":]; print("   from 2025: Sharpe", s(z), "t", round(z.mean() / z.std() * len(z) ** .5, 1), "before costs", s(g), "one hour late, before costs", s(go(n, pos, cost=0, late=1)[0]["2025":]))
    for k, q in (("longs", pos.clip(lower=0)), ("shorts", pos.clip(upper=0))): r = clean(go(n, q)[1]); print("   ", k, {a: r[a] for a in ("sharpe", "t", "gross_bps", "years")})
    if K[n][2] is None:
        live = K[n][1]; m = pos.where(live).mean(axis=1); r1 = clean(judge(live.astype(float).mul(m, axis=0).fillna(0), K[n][0], live, fu)[1]); q = pos.where(live).sub(m, axis=0).fillna(0); r2 = clean(judge(q, K[n][0], live, fu)[1]); r3 = clean(judge(q, K[n][0], live, fu, cost=0)[1]); print("    the common bet", {a: r1[a] for a in ("sharpe", "t", "gross_bps", "years")}, "\n    what each coin adds", r2["sharpe"], "before costs", r3["sharpe"], "bps", r3["gross_bps"], r3["years"])
    h = clean(judge(K[n][1].astype(float), K[n][0], K[n][1], fu)[1]) if K[n][2] is None else None; print("    holding all coins", h and (h["sharpe"], h["years"]))
