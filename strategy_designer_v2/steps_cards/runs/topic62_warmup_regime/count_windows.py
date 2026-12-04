"""Topic 62, side measure: the research coin-windows a regime strategy can use when the wrapper loads twice the
regime's history (today: 950 days for the agitation, 440 for the trend) and when it loads the history once (475, 220).
Reads the coins' dates and the research windows only (common/coins.py's left_out, unchanged); writes count_windows.json.
Why this cannot leak: dates only, no price is read."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
import coins as C  # noqa: E402

wins = json.loads(C.WINDOWS.read_text())
coins = C.portfolio_group()
out = {}
for label, days in (("no warm-up", 0), ("trend once 220", 220), ("trend twice 440", 440),
                    ("agitation once 475", 475), ("agitation twice 950", 950)):
    n = {"all": 0, "check": 0}
    for c in coins:
        d = C.dates(c)
        for w in wins:
            if C.left_out(c, w["test"]["start"], w["test"]["end"], days=d, warmup_seconds=days * 86400 or None) is None:
                n["all"] += 1
                n["check"] += w["test"]["start"] >= C.CHECK_FROM
    out[label] = n
    print(label, n)
out["coins"], out["windows"] = len(coins), len(wins)
(HERE / "count_windows.json").write_text(json.dumps(out, indent=1))
