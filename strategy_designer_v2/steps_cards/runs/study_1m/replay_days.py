"""The replay without hindsight of v28 (portfolio_rule_judge), with its positions and trades: per (day, coin), the sum over the strategies
held of weight x return after the engine's costs (r), x position at the previous close (p), x share traded (t). The strategies held at each
step are the committed ones (portfolios/v28/honest.held.json.gz); their weights are the judge's own function on the windows before.
Proof: its daily mean over the coins equals honest.daily.csv.gz. Cached outside git (STUDY_CACHE).
Why this can't leak: the holdings and weights of window k+1 are made from windows 1 to k (judge_rule.py)."""
import gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
os.environ.setdefault("PORTFOLIO_RULE_JUDGE_CACHE", os.environ.get("STUDY_CACHE", "/tmp") + "/judge")
sys.path[:0] = [str(STEPS / p) for p in ("orchestration/portfolio_rule_judge/helper", "../../live_preparation/coin_choice/helper", "common")]
import judge_rule as jr, backtest as bt, coins as cn  # noqa
CACHE = Path(os.environ.get("STUDY_CACHE", "/tmp"))
def one(k):
    r = jr.ROWS[k]; jr.common(k)
    d = bt.book_days(jr.up.record_dir(r), cn.common_record_coins())
    return k, d.set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]
def load():
    f = CACHE / "replay_days.pkl"
    if f.exists(): return pd.read_pickle(f)
    held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]
    names = sorted({k for v in held.values() for k in v})
    with ProcessPoolExecutor(4) as ex: D = dict(ex.map(one, names, chunksize=2))
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r))
    W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); out = []
    jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
    for k, hs in held.items():
        k = int(k); w = jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls)
        a, z = W[k]["test"]["start"], W[k]["test"]["end"]
        x = pd.concat([D[h][(D[h].index.get_level_values("day") >= a) & (D[h].index.get_level_values("day") <= z)].fillna(0) * v for h, v in w.items()])
        out.append(x.groupby(level=["day", "coin"]).sum())
    x = pd.concat(out).sort_index(); x.columns = ["r", "p", "t"]; pd.to_pickle(x, f); return x
if __name__ == "__main__":
    x = load(); mine = x.r.groupby(level="day").mean()
    ref = pd.read_csv(STEPS / "orchestration/combine/portfolios/v28/honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]
    j = pd.concat([mine, ref], axis=1).dropna(); print("days", len(mine), len(ref), "shared", len(j), "largest daily gap", float((j.iloc[:, 0] - j.iloc[:, 1]).abs().max()), "mean", float(mine.mean()), float(ref.mean()))
