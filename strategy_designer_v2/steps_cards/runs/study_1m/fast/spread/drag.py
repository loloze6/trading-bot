"""What the measured cost changes for the bot, points of return a year (sum of days, not compounded).   VENV_PYTHON drag.py -> drag.json
The bot's day charges the mean over the day's coins of traded x cost x 0.82 (bot_positions.py). Here: the same with (measured cost of the coin that year - 9.5 bps). Reads day, coin, traded only: no gain, in any year.
Corrected line: the measured cost moved by check_past.json's wide-strict gap of that year, when that file exists. Before April 2022 the market had no book: the year's cost is used for its first months too."""
import json, numpy as np, pandas as pd, book
T = pd.DataFrame([{"coin": q["k"][0], "day": q["k"][1], "c250": x["250"], "c2500": x["2500"]} for q in map(json.loads, open("/root/spread/sample.jsonl")) if (x := q.get("20"))]); T["year"] = T.day.str[:4].astype(int); C = T.groupby(["year", "coin"])[["c250", "c2500"]].mean() + 5
P = pd.read_csv(book.HERE.parent / "bot_positions_from_2022.csv.gz", usecols=["day", "coin", "traded"]).groupby(["day", "coin"], as_index=False).traded.sum(); P["year"] = P.day.str[:4].astype(int); P = P.join(C, on=["year", "coin"]); f = book.HERE / "check_past.json"; K = json.loads(f.read_text()) if f.exists() else {}
out = {}
for y, g in P.groupby("year"):
    n, turn = g.day.nunique(), g.groupby("day").traded.mean() * .82; o = {"days": n, "traded a year, times the money": round(float(turn.mean() * 365), 1), "of trades with a measured cost, of 100": round(100 * float(g.traded[g.c250.notna()].sum() / g.traded.sum()), 1), "charged at 9.5, points a year": round(float(turn.mean() * 365 * 9.5 / 100), 1)}
    for z in ("c250", "c2500"):
        s = K.get(str(y), {}).get(f"{z[1:]}: wide strict less narrow, ± 1 error", [0])[0]
        for t, m in (("", 0), *((((", corrected", s),)) if K else ())): e = (g[z] + m - 9.5).fillna(0) * g.traded; o[f"more than charged, {z[1:]} USD{t}"] = round(float(e.groupby(g.day).mean().mean() * .82 * 365 / 100), 1)
    out[int(y)] = o
print(pd.DataFrame(out).to_string()); (book.HERE / "drag.json").write_text(json.dumps(out, indent=0) + "\n")
