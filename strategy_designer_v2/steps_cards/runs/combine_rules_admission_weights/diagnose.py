"""Why change 3 lowers the return at equal risk (a reading, after proof.py; no rule changed): the same strategies under
(i) the picture's form, weight proportional to 1 / its whole-backtest volatility (lookahead), the sum kept;
(ii) rule 5 x (reference / whole-backtest volatility), the sum kept (the card's form, but lookahead);
(iii) the card's factor (trailing 365 days): how its factors are spread, and the days in a position behind them."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
STEPS = Path(__file__).resolve().parents[2]; OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import combine as cb, update as up  # noqa: E402
p = json.loads((OUT / "proof.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
res = {}
for name, src in (("v7", "v7"), ("changes 1+2", "changes 1+2 (rule 5 fixed)")):
    w = p[src]["weights_rule5"]
    own = {k: cb.portfolio({k: 1.0}, rows, up.COMMON)[0] for k in w}
    sd = {k: float(own[k].std()) for k in w}
    held = {k: float((own[k] != 0).mean()) for k in w}
    inv = {k: 1 / sd[k] for k in w}; s = sum(w.values()) / sum(inv.values())
    pic = {k: inv[k] * s for k in w}
    ref = sum(w.values()) / sum(w[k] / sd[k] for k in w)
    form = {k: w[k] * ref / sd[k] for k in w}
    _, F = cb.daily_weights(w, rows, up.COMMON)
    st = F.stack()
    out = {}
    for lab, ww in (("picture form, lookahead", pic), ("rule 5 x factor, lookahead", form)):
        m = up.measure(ww, rows)["this version"]
        out[lab] = {"sharpe": m["sharpe"], "worst_fall": m["worst_fall"], "at20": m[up.AT_FALL]}
    out["trailing factor spread"] = {"share of book-days above 3": round(float((st > 3).mean()), 3),
                                     "share below 1/3": round(float((st < 1 / 3).mean()), 3),
                                     "quantiles 5/50/95": [round(float(x), 3) for x in st.quantile([.05, .5, .95])]}
    out["share of days with a return not 0, by book"] = {k[:50]: round(v, 3) for k, v in sorted(held.items(), key=lambda t: t[1])}
    res[name] = out
(OUT / "diagnose.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
