"""Do the five daily strategies the replay holds most after 074-01 hang on midnight too? Same method as midnight.py (same engine, coins, windows to 2021-12-31, clocks 00, 06, 12, 18 h UTC).
  VENV_PYTHON midnight_more.py      -> midnight_more.json, .md   (resumable: a strategy on a clock at a time)
RULES, written before any result (2026-12-24, 03:45 Paris):
- The five: the largest summed weights in the replay to 2021 among daily strategies, 074-01 left out (done): 122-02.d1, 036-01, 122-02, 031-01.g1.d1, 134-01. Chosen on their weight, not on a result.
- 9.5 bps on what is traded; funding at the usual rate (0.0237 % a day, paid by a long, received by a short), the same on every clock; equal shares over the coins of the day.
- Each strategy: midnight.py's reading (the three other clocks' average Sharpe over midnight's: HANGS under 0.5, HOLDS from 0.6). One Sharpe is known to about 0.4, so one line alone decides little.
- THE ANSWER is on the five together: their books at equal risk, averaged, on each clock; same thresholds; with the 5 to 95 of 100 of "midnight less the others" (30-day blocks drawn again, 1,000 times).
- Two strategies of one brief (122-02) count twice in it; the average of the four briefs is shown beside.
- Proof: at midnight each gives its committed record's own coin-days.
- What it cannot tell apart: something true of midnight itself, and luck. They were confirmed at midnight, so midnight is where their luck was picked: some fall on the other clocks is expected even of a
  real effect. Either way midnight's own figure is then too high. A strategy that reads the weekday changes its meaning a little on another clock: said beside it.
- Expected: together between 0.5 and 0.8; the 5-day and 20-day ones hold better than those that sell or buy a single day. A measure of known strategies, no variant, nothing chosen from it.
Why this can't leak: a day of any clock is used from its close; finished plans; no price after 2021-12-31 is in the folder."""
import json, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import midnight as N; B = N.B
KS = ["night20261210_c2b_run__122-02.d1_concentrated-fall-of-real-size_1d", "night20261210_c2b_run__036-01.g1.b1_scaled-fall-rebound-more-coins_1d", "night20261210_c2b_run__122-02_concentrated-fall-share-rebound_1d", "night6_indecision_run__031-01.g1.d1_rebound-grows-with-volatility_1d", "v8coins_direction_run__134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days_1d"]
BRIEF = [0, 1, 0, 2, 3]; CL = (0, 6, 12, 18); FUND = .000237; sh = lambda g: round(float(g.mean() / g.std() * 365 ** .5), 2)
def ratio(s): return None if s[0] <= 0 else round(sum(s[1:]) / 3 / s[0], 2)
def word(q): return "midnight itself earns nothing" if q is None else "HANGS ON MIDNIGHT" if q < .5 else "HOLDS" if q >= .6 else "not decided"
if __name__ == "__main__":
    cr, bt = B.engine(); COINS = N.COINS = cr.coins.common_record_coins(); W = json.loads(cr.WINDOWS.read_text()); ws = [i + 1 for i, w in enumerate(W) if w["test"]["end"] <= "2021-12-31"]; STEPS = B.HERE.parents[3]; f = lambda k, o: B.OUT / f"{B.name(f'{k}{o}')}.csv.gz"
    with ThreadPoolExecutor(4) as pool:
        for o in CL:
            todo = [k for k in KS if not f(k, o).exists()]
            if todo: have = N.folder(o)
            for k in todo: run, i = k.split("__"); r = B.one({"k": f"{k}{o}", "plan": str(STEPS / f"03_test_plan/{run}/plans/{i}.md"), "bar": "1d", "coins": {c: ws for c in have}}, cr, bt, pool, W); print(o, k[:70], f"{r[0]} of {r[1]}, {r[3]:.0f} s, not run {len(r[2])}", r[2][:1], flush=True)
    ec = {c: bt.engine_cost(c) for c in COINS}; out = {"strategies": {}}; G = {}
    for k in KS:
        run, i = k.split("__"); D = {o: pd.read_csv(f(k, o), parse_dates=["day"]) for o in CL}; L = {}
        for o, d in D.items(): e = d.coin.str[:-3].map(ec); g = d.assign(net=d.ret + d.turn * (e - 9.5e-4) - d.prev_pos * FUND).groupby("day").net.mean(); G[k, o] = g; L[f"{o:02d} h"] = {"sharpe": sh(g), "earned per dollar traded, bps": round(1e4 * float((d.ret + d.turn * e).sum() / d.turn.sum()), 1), "coin-days in position": int((d.prev_pos != 0).sum())}
        ref = bt.book_days(STEPS / f"04_backtest/{run}/common/backtests/{i}", COINS); ref = ref[ref.day <= "2021-12-31"]; m = D[0].merge(ref, on=["day", "coin"], suffixes=("", "_r")); q = ratio([L[f"{o:02d} h"]["sharpe"] for o in CL]); cfg = (STEPS / f"03_test_plan/{run}/plans/{i}_config.json").read_text()
        out["strategies"][i] = L | {"the others over midnight": q, "reading": word(q), "reads the weekday": "Weekday" in cfg, "proof at midnight": {"coin-days here, record, shared": [len(D[0]), len(ref), len(m)], "largest gap of return": float((m.ret - m.ret_r).abs().max())}}
    days = sorted(set.intersection(*[set(g.index) for g in G.values()])); Z = {o: pd.DataFrame({k: G[k, o].reindex(days) / G[k, o].reindex(days).std() for k in KS}) for o in CL}
    def together(name, book):
        A = np.column_stack([book(Z[o]) for o in CL]); s = [sh(pd.Series(a)) for a in A.T]; n = len(A) // 30; Y = A[:n * 30].reshape(n, 30, 4); rng = np.random.default_rng(0); S = lambda y: y.mean(0) / y.std(0) * 365 ** .5; V = [(lambda v: v[0] - v[1:].mean())(S(Y[rng.integers(0, n, n)].reshape(-1, 4))) for _ in range(1000)]; q = ratio(s)
        out[name] = {"sharpe at 00, 06, 12, 18 h": s, "the others over midnight": q, "midnight less the others, 5 to 95 of 100": [round(float(v), 2) for v in np.percentile(V, [5, 95])], "reading": word(q)}
    together("THE FIVE TOGETHER", lambda z: z.mean(axis=1)); together("the four briefs", lambda z: z.T.groupby(BRIEF).mean().T.mean(axis=1)); out["days"] = len(days)
    T = ["# The five daily strategies held most, on four clocks, to 2021 (`midnight_more.py`)", "", "| Strategy | Sharpe at 00 h | 06 h | 12 h | 18 h | Others over midnight | Per dollar traded, bps, 00 / 06 / 12 / 18 | Reading |", "|" + "---|" * 8]
    for i, L in out["strategies"].items(): c = [L[f"{o:02d} h"] for o in CL]; T.append(f"| {i}{' (reads the weekday)' if L['reads the weekday'] else ''} | " + " | ".join(str(x["sharpe"]) for x in c) + f" | {L['the others over midnight']} | {' / '.join(str(x['earned per dollar traded, bps']) for x in c)} | {L['reading']} |")
    for n in ("THE FIVE TOGETHER", "the four briefs"): L = out[n]; T.append(f"| **{n}** | " + " | ".join(map(str, L["sharpe at 00, 06, 12, 18 h"])) + f" | {L['the others over midnight']} | midnight less the others: {L['midnight less the others, 5 to 95 of 100']} | **{L['reading']}** |")
    (B.HERE / "midnight_more.json").write_text(json.dumps(out, indent=1) + "\n"); (B.HERE / "midnight_more.md").write_text("\n".join(T) + "\n"); print("\n".join(T)); print(json.dumps({i: L["proof at midnight"] for i, L in out["strategies"].items()}))
