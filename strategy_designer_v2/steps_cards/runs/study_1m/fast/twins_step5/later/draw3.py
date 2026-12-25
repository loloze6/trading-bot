"""THE PARENTS WITHOUT A DAILY FILE: which parents of the 85 grown drawn books (grown.csv) have no chart file in git, so that their own A after 2021 cannot be read. Not a draw: all of them.   VENV_PYTHON later/draw3.py   -> draw3.csv, then make.py and bets.py with SAMPLE=3 -> made3/
Daily first, then 4 hours, then hourly, so that a stop leaves the most. A parent planned in a run and in its replay is taken in the run. No answer is read here."""
import subprocess; from pathlib import Path; import pandas as pd
L = Path(__file__).resolve().parent; S = L.parents[4]; g = pd.read_csv(L / "grown.csv"); P = sorted(g.parent.dropna().unique()); F = subprocess.run(["git", "ls-files", "04_backtest", "03_test_plan"], cwd=S, capture_output=True, text=True).stdout.split("\n")
has = {f.split("/")[-2] for f in F if f.endswith("/chart_bars.csv.gz") and "/unseen_coins/" not in f}; run = {}
for f in F:
    if "/plans/" in f and f.endswith(".md") and not f.split("/")[1].startswith("replay_"): run.setdefault(Path(f).stem, f.split("/")[1])
d = pd.DataFrame([{"machine": "premium", "bar": p.rsplit("_", 1)[1], "run": run[p], "id": p} for p in P if p not in has]); d["o"] = d.bar.map({"1d": 0, "4h": 1, "1h": 2}); d = d.sort_values(["o", "id"]).drop(columns="o").reset_index(drop=True); d.insert(0, "n", d.index + 1); d.to_csv(L / "draw3.csv", index=False); print(len(P), "parents,", len(d), "to make", d.bar.value_counts().to_dict())
# The machine column and the order (hourly first) were then set by hand to share the 43 among three machines.
