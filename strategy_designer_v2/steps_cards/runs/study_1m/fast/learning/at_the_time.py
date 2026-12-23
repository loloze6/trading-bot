"""Rule 17: learning_trees_4h, settings unchanged, on the 25 coins MOST TRADED AT THE TIME, dead ones in; and on coins it never saw. A check, not a variant.
  VENV_PYTHON at_the_time.py list|unseen      -> LEARN_CACHE/time_<...>.pkl, tables/at_the_time_<...>.json
The list of the day, as in scales/at_the_time.py: the 25 most traded (USDT) over the 30 days before, listed 90 days, among all Binance USDT pairs of fetch_hours.py, removed ones in; the 4 final coins, money
coins and tokens with borrowing out.
 list    taught on the coins that had been on the list by then (from the hour they entered it), traded on the list of the day. "All coins" and "the others" in the signals = the list of the day.
 unseen  taught on our 25 (as the candidate), traded ONLY on the list's coins that are not ours: never seen by the model. "All coins" = our 25, as it was taught.
 A coin that leaves the list is sold that hour. Money: equal parts over the list of the day (unseen: over its unseen coins). Binance's closes, 9.5 bps, funding (no rate on file: a short receives nothing).
WRITTEN BEFORE: it stands if on `list` the Sharpe after costs is at least 0.5 and it still earns one hour late (rule 17); what it learned is general if `unseen` does the same.
EXPECTED: lower than on our 25 (3.80): list 1.5 to 3, unseen 1 to 2.5.
Why this can't leak: the list uses days before; signals and training as in walk.py; to 2021-12-31."""
import json, sys
from multiprocessing import get_context
import numpy as np, pandas as pd
import walk as W, fast, signals as S
OURS = list(fast.COINS); A = "2018-04-01"
def listed(n=25):
    d = {f.stem: pd.read_pickle(f)[["close", "value"]] for f in sorted((S.CACHE / "hours").glob("*.pkl"))}; ix = pd.date_range("2017-08-17 04:00", S.END, freq="h"); C, V = (pd.DataFrame({c: x[k] for c, x in d.items()}).reindex(ix) for k in ("close", "value"))
    v = V.resample("D").sum(min_count=1).rolling(30, min_periods=20).mean().shift(1).reindex(ix.normalize()).set_axis(ix); return v.where((C.notna().cumsum() >= 2160) & C.notna()).rank(axis=1, ascending=False) <= n
def part(q): s, w, *_ = W.walk("trees", 4, X, b, b["close"], teach=T, quarters=q); z = slice(q[0], q[-1] - pd.Timedelta("1h")); return s[z], w[z]
def judge(pos, C, M):
    n = M.sum(axis=1).replace(0, np.nan)
    def one(late=0, cost=9.5e-4): h, r, g, c, f, t, _ = fast.run(pos, fast.panel_from(C, "1h"), late, cost); return (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()[A:], g[A:], t[A:]
    d, g, t = one(); per = lambda k: round(1e4 * float(g[k].sum().sum() / t[k].sum().sum()), 1) if k and t[k].sum().sum() else None; ours, oth = [c for c in C if c in OURS], [c for c in C if c not in OURS]; last = C.apply(lambda x: x.last_valid_index()); dead = [c for c in C if last[c] < pd.Timestamp("2021-12-01")]
    return {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2), "one hour late": fast.sh(one(1)[0]), "at 15 bps": fast.sh(one(0, 15e-4)[0]), "at 20 bps": fast.sh(one(0, 20e-4)[0]), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "without the best 20 days": fast.sh(d.drop(d.nlargest(20).index)),
            "bps a dollar traded": per(list(C)), "ours": per(ours), "the others": per(oth), "removed from Binance by 2021-12": [len(dead), per(dead)], "dollars traded on ours, of 100": round(100 * float(t[ours].sum().sum() / t.sum().sum())), "coins traded": int((t.sum() > 0).sum()), "of them earning before costs": int((g.sum()[t.sum() > 0] > 0).sum())}
if __name__ == "__main__":
    what = sys.argv[1]; M = listed(); keep = [c for c in M if M[c].any() or c in OURS]; M = M[keep]; mine = pd.DataFrame(np.isin(keep, OURS)[None, :].repeat(len(M), 0), M.index, keep); X, b = S.build(keep, among=M if what == "list" else mine); assert list(b["close"]) == keep
    T = M.cummax() if what == "list" else mine
    with get_context("fork").Pool(4) as p: got = p.map(part, [W.Q[i:i + 2] for i in range(len(W.Q) - 1)][::-1], chunksize=1)[::-1]
    s, w = (pd.concat([g[j] for g in got]).reindex(M.index) for j in (0, 1)); trade = M if what == "list" else M & ~mine; pos = W.rule((s * w * b["s"] * 2).where(trade)); pd.to_pickle({"size": s, "way": w, "pos": pos, "trade": trade}, S.CACHE / f"time_{what}.pkl")
    out = judge(pos, b["close"], trade); share = (M & mine).sum(axis=1) / M.sum(axis=1).replace(0, np.nan); out["coins ever on the list"] = int(M.any().sum()); out["of the list, ours, of 100"] = {int(y): round(100 * float(v.mean())) for y, v in share[A:].groupby(share[A:].index.year)}
    if what == "unseen": o = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl")["way"]; out["largest difference with the candidate's sayings on our coins"] = float((w[list(o)] - o).abs().max().max())
    (W.RES / f"at_the_time_{what}.json").write_text(json.dumps(out, indent=1) + "\n"); print(what, json.dumps(out, indent=1), flush=True)
