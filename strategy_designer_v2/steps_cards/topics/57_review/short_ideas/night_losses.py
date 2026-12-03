"""Short ideas, a picture (runs/SHORT_IDEAS_PICTURE_RUN.md), question 2: where the night's ideas lost, by box (the coin's
regime at the previous close x the side then), inside or outside the run's target box, on held or late labels; how often
each idea held a position; the coins' own drift by box (what a full short would have made there).

  VENV_PYTHON topics/57_review/short_ideas/night_losses.py SCRATCH OUT_JSON

SCRATCH holds sides.json (sides.py), rebuilt/<run>/<record>/ (rebuild.py) and ros/<run>__<record>.json
(regime_or_strategy.py --record --json on each rebuilt record). Points: sums of contributions, as the tool gives them
(a record as a portfolio of itself, each day the mean over its coins)."""
import json, sys
from pathlib import Path

import pandas as pd

STEPS = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as A  # noqa: E402

TARGET = {"night20261203_r01_run": "rising agitated short", "night20261203_r02_run": "choppy calm short",
          "night20261203_r03_run": "rising calm short", "night20261203_r04_run": "falling calm short"}


def main():
    sc, out = Path(sys.argv[1]), Path(sys.argv[2])
    sides = {(r["run"], r["id"]): r for r in json.loads((sc / "sides.json").read_text())}
    rows, ideas = [], []
    for f in sorted((sc / "ros").glob("*.json")):
        run, pid = f.stem.split("__", 1)
        j = json.loads(f.read_text())
        for r in j["by_box"]:
            if r["element"] == "regime":
                rows.append({"run": run, "id": pid, **r})
        b = pd.read_csv(sc / "rebuilt" / run / pid / "chart_bars.csv.gz")
        s = sides.get((run, pid), {})
        ideas.append({"run": run, "id": pid, "side": s.get("side"), "short_share": s.get("short_share"),
                      "verdict": s.get("verdict"), "net": round(j["net"], 2),
                      "bars": len(b), "bars_in_position": int((b.position.abs() > 1e-9).sum())})
    r = pd.DataFrame(rows)
    r["target"] = r.group == r.run.map(TARGET)
    r["side"] = r.group.str.split().str[-1]
    by_box = r.groupby(["run", "group", "verdict"]).agg(net=("net", "sum"), coin_days=("coin_days", "sum")).reset_index()
    by_place = r.groupby(["run", "target", "verdict"]).agg(net=("net", "sum"), coin_days=("coin_days", "sum")).reset_index()
    by_side = r.groupby(["run", "side", "verdict"]).agg(net=("net", "sum"), coin_days=("coin_days", "sum")).reset_index()
    # the coins' own drift by box: the coin's close-to-close return on every coin-day of one rebuilt record per run
    drift = []
    for run in TARGET:
        recs = sorted((sc / "rebuilt" / run).glob("*/chart_bars.csv.gz"))
        if not recs:
            continue
        c = A.record_coin_days(recs[0].parent)          # each coin-day's regime at the previous close (the box's label)
        px = {k: pd.read_csv(A.bx.DATA / f"kraken_{k}_1d.csv", usecols=["timestamp", "close"])
              .assign(day=lambda x: pd.to_datetime(x.timestamp)).set_index("day").close for k in c.coin.unique()}
        c["coin_ret"] = [px[k].get(d) / px[k].get(d - pd.Timedelta(days=1)) - 1
                         if d in px[k].index and d - pd.Timedelta(days=1) in px[k].index else None
                         for k, d in zip(c.coin, c.day)]
        c = c[c.regime.notna() & c.coin_ret.notna()]
        g = c.groupby("regime").coin_ret
        for reg, x in g:
            drift.append({"run": run, "regime": reg, "coin_days": int(len(x)), "mean_daily_pct": round(100 * x.mean(), 4),
                          "up_day_share": round(float((x > 0).mean()), 3)})
    out.write_text(json.dumps({"by_box": by_box.to_dict("records"), "by_place": by_place.to_dict("records"),
                               "by_side": by_side.to_dict("records"), "ideas": ideas, "drift": drift}, indent=0) + "\n")
    pd.set_option("display.width", 200)
    print(by_place.pivot_table(index=["run", "target"], columns="verdict", values=["net", "coin_days"]).round(1).to_string())
    print(by_side.pivot_table(index=["run", "side"], columns="verdict", values=["net", "coin_days"]).round(1).to_string())
    print(pd.DataFrame(drift).to_string())


if __name__ == "__main__":
    main()
