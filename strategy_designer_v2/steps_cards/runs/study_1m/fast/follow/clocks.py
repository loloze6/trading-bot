"""Digs 13 and 14: the test of the clocks written in CLOCKS.md.   VENV_PYTHON follow/clocks.py -> follow/clocks.json, clocks.md
On plan.json's random windows: changes of price over 100 ms, Binance's middle seen through its trades (data.middle), Kraken's middle (rebuilt book), Bitfinex's last trade; the lag is the shift from -3 to +3 s where the two are most alike (correlation). A window counts if its best likeness is 4 times its error (1 / root of the number of steps where both sides moved or not) and the window passed proof (data.py).
Also: the share of the likeness found at shifts under 0 (Kraken before Binance), and the lag of whole coin-days joined.   Marks: CLOCKS.md's.
Why this can't leak: a test of the stamps; nothing is chosen on it but whether they are trusted."""
import json
import numpy as np, pandas as pd
import data as D
S = np.arange(-30, 31)
def grid(t, p, a, z): g = np.arange(a, z, 100); i = np.searchsorted(t, g, side="right") - 1; return np.where(i >= 0, p[np.maximum(i, 0)], np.nan)
def like(x, y):
    """correlation of x now with y k steps later, for each k"""
    x, y = (np.nan_to_num(np.diff(np.log(v))) for v in (x, y)); q = np.quantile(np.abs(x[x != 0]), .99) if (x != 0).any() else 1; r = np.quantile(np.abs(y[y != 0]), .99) if (y != 0).any() else 1; x, y = np.clip(x, -q, q), np.clip(y, -r, r); n = len(x); o = []
    for k in S: a, b = (x[:n - k], y[k:]) if k >= 0 else (x[-k:], y[:n + k]); d = (a.std() * b.std()); o.append(((a - a.mean()) * (b - b.mean())).mean() / d if d else 0)
    return np.array(o), n
R, C = [], {}
ok = pd.read_csv(D.HERE / "proof.csv").set_index(["coin", "day"]).ok
for c in ("BTC", "ETH", "GRT", "CRV"):
    for p in D.PLAN:
        f = D.D / f"book_{c}_{p['day']}.npz"
        if not f.exists() or not ok.get((c, p["day"]), False): continue
        a = D.ms(f"{p['day']} {p['start']}"); z = a + D.LONG.get(c, 60) * 60000; B = np.load(f)["B"]; b = D.trades(c, p["day"]); b = b[(b[:, 0] >= a - 600000) & (b[:, 0] < z)]; k = grid(B[:, 0], (B[:, 1] + B[:, 3]) / 2, a, z); n = grid(*D.middle(b), a, z); P = {"Kraken behind Binance": (n, k)}
        g = D.D / f"bf_{c}_{p['day']}.npy"
        if g.exists() and len(x := np.load(g)) > 20: v = grid(x[:, 0], x[:, 1], a, z); P |= {"Kraken behind Bitfinex": (v, k), "Bitfinex behind Binance": (n, v)}
        for w, (x, y) in P.items(): l, m = like(x, y); j = int(l.argmax()); R.append({"coin": c, "day": p["day"], "kind": p["kind"], "pair": w, "lag s": S[j] / 10, "likeness": round(float(l[j]), 3), "errors": round(float(l[j] * m ** .5), 1), "before 0, of 100": round(100 * float(np.clip(l[S < 0], 0, None).sum() / max(np.clip(l, 0, None).sum(), 1e-9)))}); C.setdefault((c, w), []).append(l)
R = pd.DataFrame(R); R["counts"] = R.errors >= 4; G = R[R.counts]; Y = G.day.str[:4]; A = []
for (c, w), g in G.groupby(["coin", "pair"]): q = g["lag s"]; A.append({"coin": c, "pair": w, "windows": len(g), "middle": q.median(), "one in ten under": q.quantile(.1), "one in ten over": q.quantile(.9), "smallest": q.min(), "largest": q.max(), "outside 0 to 1 s": int(((q < 0) | (q > 1)).sum()), **{y: g[g.day.str[:4] == y]["lag s"].median() for y in ("2024", "2025", "2026")}, "all windows together": S[int(np.mean(C[c, w], 0).argmax())] / 10, "likeness": round(float(g.likeness.median()), 2)})
A = pd.DataFrame(A); O = {}
for c in ("BTC", "ETH"):
    g = lambda w: A[(A.coin == c) & (A.pair == w)].iloc[0]; k, f, b = (g(w) for w in ("Kraken behind Binance", "Kraken behind Bitfinex", "Bitfinex behind Binance")); O[c] = {"between 0 and 1 s": bool(0 <= k.middle <= 1 and k["one in ten under"] >= 0 and k["one in ten over"] <= 1), "does not wander": bool(max(k["2024"], k["2025"], k["2026"]) - min(k["2024"], k["2025"], k["2026"]) <= .3), "three clocks agree": bool(abs(k.middle - f.middle - b.middle) <= .3)}
O["TRUSTED TO A SECOND"] = all(all(v.values()) for v in O.values()); (D.HERE / "clocks.json").write_text(json.dumps({"marks": O, "table": A.to_dict("records"), "windows": R.to_dict("records")}, indent=1, default=float) + "\n")
av = {c: np.round(np.mean(C[c, "Kraken behind Binance"], 0), 3) for c in ("BTC", "ETH", "GRT", "CRV") if (c, "Kraken behind Binance") in C}; T = "Lag in seconds where the 100 ms changes are most alike, on random windows\n\n" + "| " + " | ".join(A.columns) + " |\n|" + "---|" * len(A.columns) + "\n" + "\n".join("| " + " | ".join(str(x) for x in r) + " |" for r in A.itertuples(index=False)) + "\n\nLikeness by shift, Kraken behind Binance, windows averaged:\n\n| s | " + " | ".join(f"{k / 10}" for k in range(-5, 21)) + " |\n|" + "---|" * 27 + "\n" + "\n".join(f"| {c} | " + " | ".join(f"{v[k + 30]:.2f}" for k in range(-5, 21)) + " |" for c, v in av.items()) + f"\n\nMARKS: {O}\n"; (D.HERE / "clocks.md").write_text(T); print(T)
