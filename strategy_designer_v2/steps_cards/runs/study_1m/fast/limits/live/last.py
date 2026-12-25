"""The one reading frozen in patient.py's header (2026-12-24, 15:01 Paris): BTC, ETH, XRP together, `stay proven` 15 minutes, decisions 2026-12-24 13:00 to 2026-12-25 00:55 UTC.     VENV_PYTHON limits/live/last.py -> last.json
Holds if the gain over going to market at once is beyond 2 errors (by clock hour). Beside, not judged: the same line on the first hours, by coin, by hour, and as written.
Why this can't leak: an execution measure on orders already finished; the hours, coins, line and mark were fixed before they were read."""
import json, sys; from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import patient as p
O = pd.concat([pd.read_csv(f) for f in sorted((p.HERE / "patient").glob("*.csv.gz"))]); O = O[O.coin.isin(["BTC", "ETH", "XRP"])]; T = pd.to_datetime(O.t, unit="s"); new = O[(T >= "2026-12-24 13:00") & (T <= "2026-12-25 00:55")]; old = O[T < "2026-12-24 13:00"]
def one(q, way="stay proven"): L = p.lines(q); return {"orders": L["orders"], "clock hours": L["clock hours"], "at once": L["at market at once, bps"]} | L[f"{way} 15"]
R = {"THE READING": one(new)}; g = R["THE READING"]; g["errors"] = round(g["gain"] / g["its error, by hours"], 2); g["HOLDS"] = bool(g["errors"] > 2)
R |= {"orders of 864 kept": len(new), "as written": one(new, "stay"), "by coin": {c: one(q) for c, q in new.groupby("coin")}, "first hours, already seen": one(old), "both": one(pd.concat([old, new]))}
f, c = p.cost(new, "stay proven", 15); R["by hour, UTC"] = pd.Series((5 + new.half).to_numpy() - c).groupby((new.t // 3600 % 24).to_numpy(), sort=False).mean().round(2).to_dict()
(p.HERE / "last.json").write_text(json.dumps(R, indent=1) + "\n"); print(json.dumps(R, indent=1))
