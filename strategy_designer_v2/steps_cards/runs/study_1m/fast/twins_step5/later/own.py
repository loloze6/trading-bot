"""THE PARENT'S OWN A AFTER 2021, the daily figures: for each plan of draw3.csv given to MACHINE and made (SAMPLE=3, make.py), bets.py's four forms on the parent's OWN coins (its plan's data-instruments, those among our 25) and the windows that began after 2021 and ended by 2025-12-31: what its verdict saw.   WHOLE_COPY=<copy> VENV_PYTHON -W ignore later/own.py MACHINE   -> made3/<n>.own.csv.gz, NO ANSWER printed
Why this can't leak: only a record of what was already judged; no window ends after 2025-12-31; coins by name."""
import csv, os, re, sys; sys.argv = sys.argv[:1] + sys.argv[1:]; from pathlib import Path
import pandas as pd; import bets as LB
L = Path(__file__).resolve().parent; C = Path(os.environ.get("WHOLE_COPY", "/root/whole_copy2")) / "strategy_designer_v2/steps_cards"
def own(t): return [c for c in (x.strip() + "USD" for x in re.search(r"^data-instruments: (.*)$", t, re.M)[1].split(",")) if c in LB.CO]
if __name__ == "__main__":
    n = 0
    for r in csv.DictReader((L / "draw3.csv").open()):
        nn = f"{int(r['n']):03d}"
        if r["machine"] != sys.argv[1] or not (L / f"made3/{nn}.json").exists(): continue
        t = (C / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md").read_text(); K = LB.daily(C / "04_backtest" / r["run"] / "common/backtests" / r["id"], r["bar"], LB.horizon(t), ("2025-12-31",), own(t), since="2021-12-31")["2025-12-31"]
        (K if K is not None else pd.DataFrame(columns=LB.FORMS)).to_csv(L / f"made3/{nn}.own.csv.gz", float_format="%.6g", compression={"method": "gzip", "mtime": 0}); n += 1
    print(n, "written")
