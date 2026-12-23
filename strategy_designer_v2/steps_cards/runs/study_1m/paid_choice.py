"""The research judges what pays at the engine's cost (about 16 bps a trade); the bot pays 9.5. Do we turn away ideas that pay?
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/paid_choice.py count      how many confirmed ideas change side in step 6 at the paid cost
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/paid_choice.py replay     the replay without hindsight, its rule unchanged, choosing at the paid cost
RULES, written before any result (2026-12-23):
- Paid cost of a coin: 5 bps, the public book's cost for 250 USD (depth.jsonl, median), and 0.86 bps, so that the average trade of the replay
  costs the 9.5 bps really paid (traded_costs.py). One value a coin, all years. A record's return is given back (engine's cost - paid cost) x the share traded.
- `replay`: the version's own rule (distinct_bets) and pool (229), nothing else changed. Both series are then PRICED at the paid cost with
  funding, so only the CHOICE differs. Worth proposing if the Sharpe over 2018-09 to 2026-08 gains 0.1 or more and from 2022 does not lose.
  One variant. Expected: +0 to +0.15: the pool holds only ideas that passed near the engine's cost.
- `count` says how many ideas outside the pool would enter; they have no backtest on the 25 coins, so their worth is not measured here.
Why this can't leak: a cost is a price list, not a result; step k reads windows 1 to k, as the judge does."""
import json, os, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAID = sys.argv[1] in ("count", "replay")
if PAID: os.environ["PORTFOLIO_RULE_JUDGE_CACHE"] = os.environ["STUDY_CACHE"] + "/judge_paid"
import capacity as cp, replay_days as rd
from replay_days import jr, bt, STEPS
D, _ = cp.depth(); ADD = .86
def paid(c): return (cp.FEE + ADD + float(cp.impact(np.array([250.]), np.array([c]), D)[0])) / 1e4 if c in D.index else bt.engine_cost(c)
def back(rec, b):
    """The day's refund on every coin-day of `b`, as a share of the coin's value."""
    cs = sorted({c[:-3] for c in b.coin.unique()}); d = bt.book_days(rec, cs)
    d["add"] = d.turn.fillna(0) * d.coin.str[:-3].map({c: max(bt.engine_cost(c), 0) - paid(c) for c in cs}); return b.merge(d[["day", "coin", "window", "add"]], on=["day", "coin", "window"], how="left")["add"].fillna(0).to_numpy()
_c, _r = jr._common, jr._research
def common(k):
    b = _c(k)
    if b is None: return None
    b = b.reset_index(drop=True); b["window"] = "w" + b.w.astype(str); a = back(jr.up.record_dir(jr.ROWS[k]), b); b["ret"] = b.ret + a
    b["next_ret"] = b.next_ret + pd.Series(a).groupby([b.coin, b.window]).shift(-1); return b.drop(columns="window")
def research(k): b = _r(k).reset_index(drop=True); b["ret"] = b.ret + back(jr.bx.research_record(jr.ROWS[k]), b); return b
def two(k):
    if not (jr.bx.research_record(jr.ROWS[k]) / "chart_bars.csv.gz").exists(): return k, None, None
    z = pd.Timestamp("2026-08-31"); out = []
    for f in (_r, research): jr._mem[("r", k)] = f(k); out.append(jr.step6_at(k, z)); 
    return k, *out
if __name__ == "__main__":
    if sys.argv[1] == "count":
        with ProcessPoolExecutor(2) as ex: R = list(ex.map(two, sorted(jr.ROWS), chunksize=4))
        n = lambda s: None if s is None else "pays" if all(s) else "only Calmar short" if s[0] else "does not pay"
        rows = pd.DataFrame([(k, jr.ROWS[k]["bar"], jr.up.has_common_record(jr.ROWS[k]), n(a), n(b)) for k, a, b in R], columns="key bar common engine paid".split())
        t = rows.groupby(["bar", "common", "engine", "paid"]).size(); print("costs, bps:", {c: (round(1e4 * bt.engine_cost(c), 1), round(1e4 * paid(c), 1)) for c in D.index[:30]}); print(t.to_string()); print("no chart", int(rows.engine.isna().sum()))
        new = rows[(~rows.common) & (rows.engine == "does not pay") & (rows.paid != "does not pay")]; print("enter:", len(new), dict(Counter(new.bar))); new.to_csv(HERE / "paid_choice_enter.csv", index=False)
        (HERE / "paid_choice_count.json").write_text(json.dumps([dict(zip(t.index.names, map(str, i)), n=int(v)) for i, v in t.items()], indent=1) + "\n")
    else:
        jr._common, jr._research = common, research
        ref = json.loads((STEPS / "orchestration/combine/portfolios/v28/honest.json").read_text()); keys = jr.universe(ref["made_before"]); print("universe", len(keys)); assert len(keys) == ref["universe"]
        jr.build_cache(sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)), 3); res = jr.judge(["distinct_bets"], keys, workers=3); r = res[0] if isinstance(res, tuple) else res
        (HERE / "paid_choice_replay.json").write_text(json.dumps(r, indent=1, default=str) + "\n"); print(json.dumps(r, default=str)[:1500])
