"""Does the gap, or funding, say how LARGE the next 4 and 24 hours' move is, beyond what past swings already say?  VENV_PYTHON size.py -> size.json
A MEASURE, asked by the study session: no way, no trade, no variant. Written before the run (2026-12-24). Days to 2021 only, the 25 research coins, Kraken spot.
- The base: scales/share/large_moves.py, forecast `all` (past swings from 1 to 720 hours, the clock).
- Added to it, a straight line in logs: log |move| on log base, and
    gap       |z| and z of the coin's own Binance premium (24 hours' average), and the log of the premium's own size against its 30 days
    funding   |z| and z of the last 24 hours of funding, and its absolute level
    us gap    |z| and z of the US gap (share/us_gap_1h.csv.gz)
    all three
  Fitted on all coins together, again each quarter, on hours whose outcome was over before it (6 months at least), so judged from 2020-09 (us gap: from 2018).
- Shown: of the truly largest fifth of the moves, how many fall in the forecast's largest fifth (chance 20 of 100): base alone, base refitted, with the addition, on the same hours; by year;
  the spread of the difference drawing the weeks again (1,000 draws).
- IT ADDS SOMETHING if the difference is at least 1 of 100 at that horizon and 5 of 100 draws or fewer are under 0. Expected: funding and the gap add under 1 (crowded markets are already moving).
Why this can't leak: signals of closed hours; the line knows only outcomes over before the quarter it serves."""
import json, sys, numpy as np, pandas as pd, wave1 as w; sys.path.insert(0, str(w.HERE.parent / "scales/share")); import large_moves as lm
fast = w.fast; px = fast.panel("1h"); C = px["close"]; ix, co = C.index, C.columns; b = w.load("binance"); S = w.signals(px)
P = (sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4).reindex(index=ix, columns=co).rolling(24, min_periods=20).mean(); a = P.abs(); zg = w.z(P); fu = S["fund"][1]; zf = w.z(fu); us = pd.read_csv(w.HERE / "share/us_gap_1h.csv.gz", index_col=0, parse_dates=True).us_gap_z.reindex(ix); us = pd.DataFrame({c: us for c in co}); cl = lambda x: x.clip(-5, 5)
G = {"gap": [cl(zg).abs(), cl(zg), np.log(a.rolling(720, min_periods=480).mean() + 1e-5) * 0 + np.log((a + 1e-5) / (a.rolling(720, min_periods=480).mean() + 1e-5))], "funding": [cl(zf).abs(), cl(zf), np.log(fu.abs() + 1e-4)], "us gap": [cl(us).abs(), cl(us)]}; G["all three"] = G["gap"] + G["funding"] + G["us gap"]; R = {}
for h in (4, 24):
    base = lm.expected(px, h); y = (C.shift(-h - 0) / C - 1).abs(); L, Y = np.log(base + 1e-5), np.log(y + 2e-4 * h ** .5)
    for n, X in G.items():
        Z = [x.where(C.notna()) for x in X]; ok = L.notna() & y.notna()
        for x in Z: ok &= x.notna()
        k = ok.to_numpy(); t = np.repeat(ix.to_numpy()[:, None], len(co), 1)[k]; B, V, A = L.to_numpy()[k], Y.to_numpy()[k], np.column_stack([x.to_numpy()[k] for x in Z]); one = np.ones(len(B)); F0, F1 = np.full(len(B), np.nan), np.full(len(B), np.nan)
        for q in pd.date_range("2018-01-01", "2021-10-01", freq="QS"):
            tr, te = t < np.datetime64(q - pd.Timedelta(hours=h + 1)), (t >= np.datetime64(q)) & (t < np.datetime64(q + pd.DateOffset(months=3)))
            if not tr.any() or t[tr].min() > np.datetime64(q - pd.Timedelta("180D")) or not te.any(): continue
            for f, M in ((F0, np.column_stack([one, B])), (F1, np.column_stack([one, B, A]))): f[te] = M[te] @ np.linalg.lstsq(M[tr], V[tr], rcond=None)[0]
        j = np.isfinite(F1); D = pd.DataFrame({"t": t[j], "y": np.abs(y.to_numpy()[k][j]), "swing": B[j], "with": F1[j], "refit": F0[j]}); big = D.y >= D.y.quantile(.8); hit = {c: big & (D[c] >= D[c].quantile(.8)) for c in ("swing", "refit", "with")}; W = pd.DataFrame({"n": big, **hit}).groupby(D.t.dt.to_period("W")).sum(); rng = np.random.default_rng(0); dr = []
        for _ in range(1000): s = W.iloc[rng.integers(0, len(W), len(W))].sum(); dr.append(100 * (s["with"] - s.swing) / s.n)
        f = lambda c, m=slice(None): round(100 * float(hit[c][m].sum() / big[m].sum()), 1); d = 100 * (hit["with"].sum() - hit["swing"].sum()) / big.sum(); u = float(np.mean(np.array(dr) <= 0)); yr = D.t.dt.year
        R[f"{h}h {n}"] = {"from": str(D.t.min().date()), "cases": len(D), "swing alone": f("swing"), "refitted": f("refit"), "with it": f("with"), "difference": round(float(d), 2), "5 to 95 of 100": [round(float(x), 2) for x in np.quantile(dr, [.05, .95])], "by year, alone and with": {int(v): [f("swing", yr == v), f("with", yr == v)] for v in sorted(yr.unique())}, "ADDS": bool(d >= 1 and u <= .05)}; print(f"{h}h {n}", R[f"{h}h {n}"], flush=True)
(w.HERE / "size.json").write_text(json.dumps(R, indent=0) + "\n")
