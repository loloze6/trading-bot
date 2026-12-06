"""Topic 62, task 2: per book of a portfolio version, the regime its plan names, the warm-up the wrapper loads for its
plan (twice the bot's required bars, asked in the venv), and the coin-days of its records whose coin history at the
previous close is shorter than the regime's need (`regime.history_bars`): "regime not ready" coin-days.

  VENV_PYTHON runs/topic62_warmup_regime/count_not_ready.py v8 v13     writes runs/topic62_warmup_regime/count_<v>.json

Reads (never writes) finished records: the common record (portfolio) and the book's own run record (steps 5 and 6).
Why this cannot leak: finished records read after the fact; nothing here feeds a decision.
"""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as AP  # noqa: E402
import regime as R  # noqa: E402
import coins as C  # noqa: E402


def count(rec, need):
    b = AP.record_coin_days(rec) if rec.exists() else None
    if b is None:
        return None
    first = pd.Series([AP.first_day(c, x) for c, x in zip(b.coin, b.bar)], index=b.index)
    hist = (b.day - pd.Timedelta(days=1) - first).dt.days + 1
    nr = hist < need
    return {"coin_days": int(len(b)), "not_ready": int(nr.sum()),
            "not_ready_in_position": int((nr & (b.prev_position.abs() > 1e-9)).sum()),
            "label_unknown": int(b.regime.isna().sum()),
            "min_history_days": int(hist.min())}


def main():
    for v in sys.argv[1:]:
        p, rows, weights = AP.version(v)
        out = []
        for k in weights:
            r = rows[k]
            name = AP.TB_book_regime(r)
            cfg = STEPS / "04_backtest" / r["run"] / "backtests" / r["id"] / "config.json"
            bar = R.record_bar(AP.record_of(r))
            warm = C.warmup_days(C.plan_warmup(sys.executable, cfg, bar)) if cfg.exists() else None
            need = R.history_bars(name) if name else 0
            own = STEPS / "04_backtest" / r["run"] / "backtests" / r["id"]
            out.append({"key": k, "regime": name, "bar": bar, "weight": weights[k], "need_days": need,
                        "wrapper_warmup_days": warm,
                        "common": count(AP.record_of(r), need) if need else None,
                        "own": count(own, need) if need else None})
            print(v, k, name, bar, need, warm, out[-1]["common"], out[-1]["own"], flush=True)
        (HERE / f"count_{v}.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
