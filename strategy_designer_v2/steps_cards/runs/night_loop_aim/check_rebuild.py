"""Check: the rebuild from stored books and weights gives each version's stored measures (Sharpe, yearly at 20 %)."""
import json
from common_read import *

out = {}
for v in ["v7", "v8", "v9", "v10", "v11"]:
    w = weights_of(v)
    d = daily(w)
    m = json.loads((PORT / v / "measures.json").read_text())["portfolio_coins"]["this version"]
    # measure's days: the same days as holding (intersection)
    hold = up.holding(w, ROWS)
    same = d.index.intersection(hold.index)
    s = stats(d.loc[same]); a = at_fall(d.loc[same])
    out[v] = {"stored": {"sharpe": m["sharpe"], "at_fall": m.get(up.AT_FALL), "days": m["days"]},
              "rebuilt": {"sharpe": s["sharpe"], "at_fall": a, "days": s["days"], "days_all": len(d)}}
    print(v, out[v])
json.dump(out, open(OUT / "check_rebuild.json", "w"), indent=1)
