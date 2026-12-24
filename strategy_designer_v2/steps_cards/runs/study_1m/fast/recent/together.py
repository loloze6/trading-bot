"""Many true but small effects in one book: does the sum pay where each alone does not? (direction 15, second step). Written and committed BEFORE any result (2026-12-24).
  VENV_PYTHON -W ignore recent/together.py build | judge
WHY: recent.py: effects true to 2021 keep their sign in 2022-24 (86 of 100) at 0.4 of their size, under a cost that did not shrink. Alone, each pays its own way in and out. Held together, one order a coin: what one
buys while another sells is not traded, and the noise of each is divided. It is the last way here to make the cost smaller without a doubtful fill.
KNOWN WHEN WRITTEN: every variant's result in 2022-24 was seen. So nothing below is chosen by it: members and weights come from the days to 2021 alone, by rules without a person's pick.
THE BOOK: the variants of recent.py that trade our 25 coins by the hour or slower (not the 76 on minutes, not twins `wide`: other coins).
- Member: t before costs, without the market's own move, of 2 or more to 2021 (2017-11-15 on). Both ways are in the list, so a wrong belief enters by its opposite.
- Weight: each member at equal swing (its position divided by the deviation of its days before costs to 2021); equal shares of the members inside a family (beliefs, shapes, scales, hours, coins, events, premium,
  size, twins); equal shares of the families. Decided every hour; a 4-hour or daily position is known at its bar's end. The sum is scaled once, by the days to 2021 (its 99th percentile = 1), cut at -1 and 1.
3 VARIANTS (433 + 3 = 436, bar t 3.9): `all` as said | `all24` the same, its last 24 hours averaged (a day to get in and out: less traded, later) | `paid` members by t AFTER costs of 2 or more to 2021, instead.
JUDGED on 2022-01-01 to 2024-12-31, Binance spot, 9.5 bps a side, funding: t 3.9, above 0 one hour late, each of the 3 years above 0. Beside: the days dealt again in blocks of 20 (1,000), the bot, double cost, to 2021
(flattered: chosen there), dollars traded a day, and the cost at which it would earn nothing.
EXPECTED: `all` strong before costs (Sharpe 1.5 to 2.5 in 2022-24), eaten after, for the fast shapes and hours carry it; `all24` near 0; `paid` 0 to 1. A pass would surprise me. If none passes, simple rules on these prices are
closed at 9.5 bps, alone and together, and it is said so.
Why this can't leak: members, weights and scale use days to 2021; positions are recent.py's functions; a position is stamped by the hour at whose end it is known, and earns from the next."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, recent as r
from recent import fast, CACHE, HERE, T, OLD, NEW, LAST
K = "t before costs, no market"; fam = lambda n: n.split()[0]
def members():
    R = [o for o in json.loads((T / "variants.json").read_text()) if o["bar"] != "1m" and not o["name"].startswith(("twins wide", "twins a)", "twins b)", "twins c)")) and o.get("old")]
    return {"all": {o["name"] for o in R if (o["old"].get(K) or 0) >= 2}, "paid": {o["name"] for o in R if (o["old"].get("t") or 0) >= 2}}
def hourly(p, bar, like):
    w = int(fast.H[bar]); p = p.fillna(0)
    if w > 1: p = p.set_axis(p.index + pd.Timedelta(hours=w - 1)).reindex(like.index, method="ffill", limit=w - 1)
    return p.reindex(index=like.index, columns=like.columns).fillna(0)
def job(k):
    j = r.jobs()[k]; S = members(); like = r.binance("1h")["close"]; out = {s: 0 for s in S}; n = {s: [] for s in S}
    if j == (r.f_twins, ("big", "wide")) or (j[0] is r.f_twins and j[1][1] == "wide"): return {}, {}
    for name, p, px, _ in r.given(j):
        if not any(name in S[s] for s in S): continue
        if px["bar"] != "1h" or set(px["close"]) - set(like) or list(px["close"]) != list(like): m = px["close"].ffill().notna() & px["close"][::-1].ffill()[::-1].notna(); a = like.ffill().notna() & like[::-1].ffill()[::-1].notna(); a = a.sum(axis=1).reindex(px["close"].index).ffill().fillna(1); p = p.mul(a / m.sum(axis=1).replace(0, np.nan), axis=0) if len(px["close"].columns) != len(like.columns) else p      # a list of fewer coins: the same money in all
        q = hourly(p, px["bar"], like); h, _, g, _, _, _, c = fast.run(q, {"close": like, "bar": "1h", "from": None}); v = float(g.sum(axis=1).div(c).fillna(0).resample("D").sum()[OLD:"2021-12-31"].std())
        for s in S:
            if name in S[s] and v > 0: out[s] = out[s] + q / v; n[s].append(name)
    return {s: x for s, x in out.items() if n[s]}, n
if __name__ == "__main__":
    if sys.argv[1] == "build":
        S = members(); print({s: {f: sum(fam(x) == f for x in v) for f in sorted({fam(x) for x in v})} for s, v in S.items()}, flush=True); J = r.jobs(); need = list(range(len(J))); F = {}; N = {}
        with ProcessPoolExecutor(3) as ex:
            for o, n in ex.map(job, need):
                for s in o: f = fam(n[s][0]); assert len({fam(x) for x in n[s]}) == 1; F[s, f] = F.get((s, f), 0) + o[s]; N.setdefault((s, f), []).extend(n[s])
        for s in S: assert sorted(x for (a, _), v in N.items() if a == s for x in v) == sorted(S[s]), (s, S[s] ^ {x for (a, _), v in N.items() if a == s for x in v})
        pd.to_pickle({k: (v / len(N[k])).astype("f4") for k, v in F.items()}, CACHE / "families.pkl"); (T / "members.json").write_text(json.dumps({f"{a}: {b}": v for (a, b), v in N.items()}, indent=0) + "\n"); print("built")
    if sys.argv[1] == "judge":
        F = pd.read_pickle(CACHE / "families.pkl"); px = r.binance("1h"); like = px["close"]; O = {}; bot = [pd.read_csv(r.FAST / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]][0]
        def scaled(x): q = float(np.quantile(np.abs(x[OLD:"2021-12-31"].where(like.notna()).stack().to_numpy()), .99)); return (x / q).clip(-1, 1)
        A = {s: scaled(sum(v for (a, _), v in F.items() if a == s) / sum(a == s for a, _ in F)) for s in ("all", "paid")}; V = {"all": A["all"], "all24": A["all"].rolling(24, min_periods=1).mean(), "paid": A["paid"]}
        for n, p in V.items():
            o = r.measure(f"together {n}", p, px, True); h, _, g, c, f, t, m = fast.run(p, px); s = lambda x: x.sum(axis=1).div(m).fillna(0).resample("D").sum()[NEW:LAST]; G, C, U, D = s(g), s(c), s(f), s(t); d = G - C - U; z = pd.concat([bot, d], axis=1).dropna(); u = (z / z.rolling(90, min_periods=60).std().shift(1)).dropna()
            y = np.load(r.KEEP / f"{r.zlib.crc32(f'together {n}'.encode()):08x}.npz"); rng = np.random.default_rng(0); L = r.NB * r.B; x = np.stack([y["D0"][np.arange(r.NB), rng.permutation(r.NB)].reshape(L) - y["K0"][:L] for _ in range(1000)]); tn = x.mean(1) / x.std(1, ddof=1) * L ** .5
            o |= {"PASSES": r.passes(o), "sharpe before costs, new": fast.sh(G), "double cost, sharpe": fast.sh(d - C), "traded a day, share of the account": round(float(D.mean()), 3), "earns nothing at, bps a side": round(1e4 * float((G - U).sum() / D.sum()), 1), "dealt again: t under it, of 100": round(100 * float((tn < o["new"]["t"]).mean()), 1), "link with the bot, by day": round(float(z.corr().iloc[0, 1]), 2), "the bot, with a quarter of the risk in it": [fast.sh(u.iloc[:, 0]), fast.sh(.75 * u.iloc[:, 0] + .25 * u.iloc[:, 1])]}; O[n] = o; print(n, json.dumps(o))
        (T / "together.json").write_text(json.dumps(O, indent=1) + "\n")
