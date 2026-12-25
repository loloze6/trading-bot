"""Does the stricter answer pick what GOES ON EARNING? (topic 88, asked by the study session, 2026-12-25)   VENV_PYTHON later.py cases | read | names    -> later.json, later.md, books.csv, names.csv        read only
BOOKS. (a) the common records of rule.py, one a book (twins counted once), 25 coins by name. (b) every plan's own record whose daily chart file is in git (766 of the 2,125 plans, on their own coins; 154 of them were NOT confirmed): the only refused ones that can be read. Lists of coins read first: none of the 4 final coins.
t TO A DATE, from cases whose window ends by it, the coin's drift counted on the same windows only: SIZED, AVERAGE, SLOPE (return on the signed forecast), each with the coins of a day pooled or not; OWN = the kind the plan asks for, pooled only if its words say so (rule.py's reading: approximate, my program and not the plan's). At least 30 case days before the date.
AFTER THE DATE, to 2026-08-31: the book's day = average over its coins present (whole/days' full record where one was made, else the committed one: flagged when over 5 % of its windows are missing). Before costs; and net of the cost we measured (spread/by_coin.csv, 250 USD, that year; a coin not in it: 12 bps). Funding not counted. At least 250 days after.
GROUPS at a date: STRICT = SIZED pooled at 2 or more | OWN ONLY = the plan's own kind at 2 or more, SIZED pooled under 2 | NEITHER. Equal weight a book: the average of the books' later Sharpe, and the Sharpe of the group held as one book.
 Errors: families drawn again (the first idea: "031-01"), and months drawn again; the larger of the two is given. RANK LINK of each t to date with later net Sharpe, error by family. Beside it: the book's own past Sharpe.
DATES: end of 2021 first: THE reading. Then end of 2022, 2023, 2024: the same, shown. 2022, 2025, 2026 apart. One rule, no other date, no other threshold than 2.
IT PICKS if, from the end of 2021, STRICT less OWN ONLY in later net Sharpe is above 0 by 2 errors, and the sign holds at two of the three other dates. A t SAYS SOMETHING if its rank link is 2 errors above 0 from the end of 2021 and above 0 at the other dates.
EXPECTED, written before: it does not pick. (a) later net Sharpe, end 2021: STRICT 0.45, OWN ONLY 0.40, NEITHER 0.30, errors about 0.12. Rank links 0.05 to 0.15, error 0.07, no kind beating another by more than its error; the past Sharpe as good as any t (finding D1: no way of choosing beat another). (b) lower everywhere (0.25, 0.20, 0.05), the refused ones lowest BECAUSE their refusal saw the later years too.
FLATTERED, all of it: these books were kept because their own test passed on data that includes the later years; OWN ONLY and NEITHER are flattered more than STRICT, since a book weak to 2021 had to be strong after to be confirmed. This works AGAINST finding that the stricter test picks. (b)'s refused ones are the counterweight, and only partly: why they have a chart file is not known.
VARIANTS: 7 kinds of t and the past Sharpe x 4 dates x 2 samples; one of them is the reading.
NAMES: v8's 15 and v28's 36, SIZED pooled on all years and to the end of 2021. Both were chosen in December 2026 on windows to 2026-08-31: "to the date it was chosen" is all years. Information.
Why this can't leak: t and drift use windows ended by the date; the days after are only averaged."""
import json, re, sys; from pathlib import Path
import numpy as np, pandas as pd
L = Path(__file__).resolve().parent; sys.path.insert(0, str(L.parent)); import rule as Q; from groups import S, H, REG, CO, rec, js, ans
sys.path.insert(0, str(S.parents[1] / "live_preparation/coin_choice/helper")); import backtest as bt
C = Path("/root/later_cases"); DATES = ("2021-12-31", "2022-12-31", "2023-12-31", "2024-12-31"); FA = H.parent; COST = pd.read_csv(FA / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(str(v).split(" ")[0]) / 1e4 if str(v)[0].isdigit() else np.nan); COST.columns = COST.columns.astype(int)
FULL = {p.name[:-7]: p for p in FA.glob("whole/days/*/*.csv.gz")}; Dn = {i: r for i, r in enumerate(x for x in pd.read_csv(FA / "whole/jobs.csv").to_dict("records") if x["part"] == "D")}; MISS = {r["key"]: r["missing"] / r["asked"] for r in pd.read_csv(FA / "whole/jobs.csv").to_dict("records")}
def full(k): i = next((i for i, r in Dn.items() if r["key"] == k), None); return FULL.get(k[:200]) or (FA / f"whole/days/D/{i:02d}.csv.gz" if i is not None and (FA / f"whole/days/D/{i:02d}.csv.gz").exists() else None)
def plan_of(run, i, common): return S / js(S / "orchestration/common_record" / run / f"{i}.json")["plan"] if common else S / "03_test_plan" / run / "plans" / f"{i}.md"
def make(a):
    kind, run, i = a; f = C / kind / f"{run}__{i}"[:220]
    if f.with_suffix(".pkl").exists(): return 0
    base = S / "04_backtest" / run / ("common/backtests" if kind == "common" else "backtests") / i; pl = plan_of(run, i, kind == "common")
    if not pl.exists(): return 1
    t = pl.read_text(); crit = t[t.index("Criterion:"):] if "Criterion:" in t else ""; h = re.search(r"Horizon: *(\d+)", crit); mm = re.search(r"Main measure: (.*)", crit); own = (re.search(r"^data-instruments: (.*)$", t, re.M) or [0, ""])[1].split(", ")
    if not h or not mm: return 1
    coins = [c[:-3] for c in CO] if kind == "common" else [c for c in own if c not in ("ICP", "CVX", "QNT", "MANA")]; h, mm = int(h[1]), mm[1].lower(); r = js(S / "05_verification" / run / ("common/verdicts" if kind == "common" else "verdicts") / i / "result.json"); d = pd.read_csv(base / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "forecast"]); d = d[d.coin.isin([c + "USD" for c in coins])]; X = []
    for (c, w), g in d.groupby(["coin", "window"], sort=False):
        cl = g.close.to_numpy(float); j = np.arange(0, len(g) - h, h)
        if len(j): X.append(pd.DataFrame({"coin": c, "day": g.timestamp.str.slice(0, 10).to_numpy()[j], "end": g.timestamp.iloc[-1][:10], "f": g.forecast.to_numpy(float)[j], "r": cl[j + h] / cl[j] - 1}))
    if not X: return 1
    x = pd.concat(X, ignore_index=True); p = full(f"{run}__{i}") if kind == "common" else None; b = pd.read_csv(p, parse_dates=["day"]) if p else bt.book_days(base, coins); b["coin"] = b.coin.str.removesuffix("USD"); ec = b.coin.map({c: bt.engine_cost(c) for c in b.coin.unique()}); b["g"] = b.ret + b.turn * ec; y = b.day.dt.year.clip(2022, 2026); lk = COST.stack().to_dict(); b["n"] = b.g - b.turn * np.array([lk.get((c, q), .0012) for c, q in zip(b.coin, y)]); s = b.groupby("day")[["g", "n"]].mean()
    st = (r.get("main_measure") or {}).get("statistic"); words = (mm + " " + str(r.get("reading")) + str((r.get("main_measure") or {}).get("name")) + str(st)).lower()
    pd.to_pickle({"x": x, "s": s, "kind": "slope" if ("slope" in mm or "regress" in mm) else "sized" if re.search(r"weight|forecast ?/ ?10|size", mm) else "average", "pooled": bool(re.search(r"cluster|same day|one day|by day|per day|a day|each day|of the day", words)), "answer": r.get("status"), "full": bool(p), "missing": MISS.get(f"{run}__{i}", 0) if kind == "common" and not p else 0, "h": h}, f.with_suffix(".pkl")); return 0
def cases():
    from concurrent.futures import ProcessPoolExecutor
    [(C / k).mkdir(parents=True, exist_ok=True) for k in ("common", "own")]; A = [("common", REG[k]["run"], REG[k]["id"]) for k in pd.read_csv(H / "rule.csv").key]; A += [("own", p.parts[-4], p.parts[-2]) for p in sorted((S / "04_backtest").glob("*/backtests/*/chart_bars.csv.gz")) if (S / "05_verification" / p.parts[-4] / "verdicts" / p.parts[-2] / "result.json").exists()]
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(make, A, chunksize=4))
    print(len(A), "asked;", sum(r), "left out (no plan, horizon or cases)")
def ts(x, upto=None):
    if upto: x = x[x.end <= upto]
    e = (x.r - x.groupby("coin").r.transform("mean")); k = (x.f.notna() & (x.f != 0) & e.notna()).to_numpy(); x, e = x[k], e[k].to_numpy()
    if x.day.nunique() < 30: return None
    f = x.f.to_numpy(float); w = np.abs(f); s = e * np.sign(f); day = x.day.to_numpy(); one = np.arange(len(x)); return {"sized": Q.tday(s, day, w)[1], "sized loose": Q.tday(s, one, w)[1], "average": Q.tday(s, day)[1], "average loose": Q.tday(s, one)[1], "slope": Q.slope(f, e, day), "slope loose": Q.slope(f, e, day, True)}
if __name__ == "__main__" and sys.argv[1] == "cases": cases()
