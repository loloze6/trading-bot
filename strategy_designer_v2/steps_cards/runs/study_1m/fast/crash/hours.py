"""Direction 30, `crash`: the 18 hours, fixed before anything else is looked at.   VENV_PYTHON crash/hours.py -> crash/hours.json
Average coin = the mean, over our 25 coins with a price that hour, of the hour's move of Kraken Futures' MARK price (made from quotes; hours, 2022-03-22 to 2026-08-31; fetched by learning/final.py fetch). The 12 largest falls and the 6 largest rises.
Two hours in a row can both be in: each is kept, its orders counted once. Why this can't leak: nothing is chosen on it but the hours; no strategy result is read."""
import json, sys
from pathlib import Path
import pandas as pd
M = pd.read_pickle("/root/cache/learning/hours_final/mark.pkl.gz"); r = M.pct_change(fill_method=None); a = r.mean(axis=1)[r.notna().sum(axis=1) >= 10]
H = [(t, "fall") for t in a.nsmallest(12).index] + [(t, "rise") for t in a.nlargest(6).index]; o = [{"hour": str(t), "kind": k, "average coin, %": round(100 * float(a[t]), 1), "coins": int(r.loc[t].notna().sum()), "worst and best coin, %": [round(100 * float(r.loc[t].min()), 1), round(100 * float(r.loc[t].max()), 1)]} for t, k in sorted(H)]
Path(__file__).with_name("hours.json").write_text("[\n" + ",\n".join(json.dumps(x) for x in o) + "\n]\n"); [print(x) for x in o]
