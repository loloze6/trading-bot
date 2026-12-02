"""Combination picture, crowding (runs/COMBINATION_PICTURE_CROWDING_RUN.md), part 1: each v7 candidate's active
coin-days on its common record: coin, day, regime (boxes.day_regimes, the one reader), side, and what the position held
at that close earns to the next close (boxes.read_book's convention). Writes active.csv.gz (local, not committed) and
candidates.csv (each candidate: confirmed and paying on its common record, in v7).

  VENV_PYTHON topics/57_review/combination_picture/crowding/extract.py

Why this cannot leak: finished records read after the fact for a picture; each day's regime uses closes up to that day.
"""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper")); sys.path.insert(0, str(STEPS / "common"))
import boxes as bx  # noqa: E402

V7 = json.loads((STEPS / "orchestration" / "combine" / "portfolios" / "v7" / "portfolio.json").read_text())
REG = {r["key"]: r for r in json.loads((STEPS / "orchestration" / "ideas_similarities_check" / "register" / "books.json").read_text())}
IN_V7 = {b["key"] for b in V7["books"]}


def main():
    parts, cands = [], []
    for i, k in enumerate(V7["candidates"]):
        r = REG[k]
        res = json.loads((STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json").read_text())
        rec = STEPS / "04_backtest" / r["run"] / "common" / "backtests" / r["id"]
        b = bx.coin_days(rec)
        b["regime"] = bx.day_regimes(b, rec, bx.DATA)
        b["ret"] = b.groupby(["coin", "window"]).value.shift(-1) / b.value - 1      # the position held at this close earns
        b = b.dropna(subset=["ret"])
        b = b[~b.set_index(["day", "coin"]).index.duplicated()]                     # a coin-day held twice: the first window
        a = b[(b.position.abs() > 1e-9) & b.regime.notna()].copy()
        a["side"] = a.position.gt(0).map({True: "long", False: "short"})
        a["s"] = i
        parts.append(a[["s", "coin", "day", "regime", "side", "ret"]])
        cands.append({"s": i, "key": k, "confirmed_paying": res.get("step5", {}).get("status") == "confirmed"
                      and res.get("step6", {}).get("status") == "profitable enough", "in_v7": k in IN_V7,
                      "active_coin_days": len(a)})
        print(i, len(a), flush=True)
    pd.concat(parts).to_csv(HERE / "active.csv.gz", index=False)
    pd.DataFrame(cands).to_csv(HERE / "candidates.csv", index=False)


if __name__ == "__main__":
    main()
