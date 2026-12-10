"""The judge's measures on three periods (2016-2021, the period the bar chooses on; from 2022; all years), today's
rules vs E1, with the judge's own frame (judge.evaluate's size: one scale per portfolio, from all years' factors).
    VENV_PYTHON reasoning/replay/validation/box_change_e1/periods.py"""
import json, sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
H = Path(__file__).resolve().parent
ST = H.parents[3]
sys.path[:0] = [str(ST / "common"), str(ST / "reasoning/judge/helper"), str(ST / "reasoning/replay/helper/parts")]
import admission as ad  # noqa: E402
import judge as jg, portfolio_book as pb, pandas as pd  # noqa: E402
spec = json.loads((H / "e1.json").read_text())
ports = {}
for name, before in (("2016_2021", "2022-01-01"), ("all_years", "2100-01-01")):
    r = ad.replay({**spec, "setting": {**spec["setting"], "before": before}, "chosen_on": ["2016-01-01", "2099-12-31"]}, [None])
    ports.setdefault("today_rules", r["today"]["weights"])
    ports[f"e1_{name}"] = r["by_setting"]["None"]["weights"]          # full register keys (short names can be shared)
B = pb.Book(jg.ACCOUNT, pb.LIVE)
split = pd.Timestamp("2022-01-01")
out = {}
for name, ws in ports.items():
    w = dict(ws)
    for k in w:
        if k not in B.R.columns:
            jg.join_candidate(B, k)
    m0 = B.m
    day = B.daily(w, None)
    size = pb.ACCEPTED / (2 * B.factors_fall(w, None))
    B.m = m0 * (size / B.file["size"])
    try:
        acc = B.daily(w, None)
    finally:
        B.m = m0
    row = {"strategies": len(w), "size": round(size, 4)}
    for span, sel in (("2016_2021", day.index < split), ("from_2022", day.index >= split), ("all_years", day.index == day.index)):
        m = pb.measures(day[sel])
        row[span] = {"yearly_accepted": round(pb.measures(acc[sel])["yearly"], 4), "calmar": m["calmar"],
                     "worst_fall": m["worst_fall"], "sharpe": m["sharpe"], "yearly": m["yearly"]}
    out[name] = row
(H / "periods.result.json").write_text(json.dumps(out, indent=1) + "\n")
for n, r in out.items():
    print(n, r["strategies"], r["size"])
    for sp in ("2016_2021", "from_2022", "all_years"):
        print("  ", sp, r[sp])
