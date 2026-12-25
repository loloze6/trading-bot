"""Dig 18, pull: how many common records are incomplete today, and why (asked by the design session, 25 December).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/stale.py   -> pull/tables/stale.csv
Every common record of the register (books.json with a result and a chart file), its 25 coins, windows 1 to 32: asked by today's rule and price files (common_record.coin_windows, the plan's own warm-up), present in the chart file. A hole = asked by today's rule, not present.
Cause, read from the coin, the bar and the window: (1) short bars, one of the 9 coins whose hourly and 4-hour files came on 2026-12-05; (2) short bars, another coin, a window ending in 2026: the file stopped at 2025-12-31; (3) all the rest: the longer warm-up asked before 2026-12-04, or a cause not named.
Why this can't leak: counts dates and files; no return is read."""
import os, sys, warnings; warnings.filterwarnings("ignore"); os.environ["PRICE_SERIES"] = "spot"; sys.argv = ["complete.py", "spot"]
from pathlib import Path; import json, pandas as pd; sys.path.insert(0, str(Path(__file__).resolve().parent)); import complete as C
jo, W = C.jo, C.W; import replay_days as rd; up, ROWS = rd.jr.up, rd.jr.ROWS; coins = C.cn.common_record_coins(); NINE = set("ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split()); R = []
for k, r in sorted(ROWS.items()):
    if not up.has_common_record(r): continue
    made = json.loads((C.jo.STEPS / "orchestration/common_record" / r["run"] / f"{r['id']}.json").read_text()).get("made_utc", ""); d = pd.read_csv(up.record_dir(r) / "chart_bars.csv.gz", usecols=["coin", "window"]).drop_duplicates(); have = {(c[:-3], int(w[1:])) for c, w in zip(d.coin, d.window)}
    try: z = C.reasons(r, coins); bar = C.plan(r)[1]
    except BaseException as e: R.append({"key": k, "bar": r["bar"], "made": made, "error": str(e)[:80]}); continue
    ask = {(c, i) for c in coins for i in z[c][0]}; miss = ask - have; one = {m for m in miss if bar != "1d" and m[0] in NINE}; two = {m for m in miss - one if bar != "1d" and W[m[1] - 1]["test"]["end"] >= "2026-01-01"}
    R.append({"key": k, "bar": bar, "made": made, "asked": len(ask), "present": len(ask & have), "missing": len(miss), "9 coins' late files": len(one), "files stopped at 2025": len(two), "longer warm-up or other": len(miss - one - two), "present but not asked today": len(have - ask), "kind": r.get("kind"), "error": ""})
R = pd.DataFrame(R); R.to_csv(C.HERE / "tables/stale.csv", index=False); n = ["asked", "present", "missing", "9 coins' late files", "files stopped at 2025", "longer warm-up or other", "present but not asked today"]
print(len(R), "records; not read:", int((R.error != "").sum())); print(R.groupby("bar")[n].sum().to_string()); print(R.assign(stale=R.missing > 0).groupby("bar").stale.agg(["size", "sum"]).to_string()); print("records touched by each cause", {c: int((R[c] > 0).sum()) for c in n[3:6]}); print("latest stale record", R[R.missing > 0].made.max(), "| made after 2026-12-06:", int((R.made >= "2026-12-06").sum()), "stale", int(((R.made >= "2026-12-06") & (R.missing > 0)).sum())); print(R[R.missing > 0].groupby(R.made.str[:10]).size().to_dict())
