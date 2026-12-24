"""Direction 20: where does the index's gain go?   DELAY_CACHE=DIR VENV_PYTHON -W ignore insurance/where.py
An explanation of sell.py's estimate, variant A (30 days, at the money), 2021-04 to 2024-12; no choice, 0 variant. One thing changed at a time: sold at the index itself without any cost; at the middle price; at the price got; with all costs."""
from sell import *
import sell
load(); real, _ = monthly("A"); new = real[real.month >= "2021-09-01"]; ratio = {}
for c in ("BTC", "ETH"): q = new[new.coin == c]; b = np.array([DV[c].asof(t + pd.Timedelta("12h")) / 100 for t in q.month]); ratio[c] = {"mid": (np.array(q.ivs.tolist()) / b[:, None]).mean(axis=0), "got": (np.array(q.gots.tolist()) / b[:, None]).mean(axis=0)}
out = {}
for lab, f in (("sold at the index", lambda c: {"mid": [1, 1], "got": [1, 1]}), ("at the middle price", lambda c: {"mid": ratio[c]["mid"], "got": ratio[c]["mid"]}), ("at the price buyers offered", lambda c: ratio[c])):
    r = {c: [trade(t, c, "A", est=(lambda q, c=c: DV[c].asof(q) / 100, f(c))) for t in pd.date_range("2021-04-01", "2024-12-01", freq="MS")] for c in ("BTC", "ETH")}; fee = {c: np.mean([x["hedge cost"] for x in v]) + .06 + .015 for c, v in r.items()}      # Deribit's fee: two options at 0.03 %, one ends with a value at 0.015 %
    out[lab] = {c: {"before fees and hedge costs, % a month": round(float(np.mean([x["gain"] for x in v]) + fee[c]), 2), "after": round(float(np.mean([x["gain"] for x in v])), 2)} for c, v in r.items()}; print(lab, out[lab])
out["price / index, average of the two legs"] = {c: {k: round(float(np.mean(v)), 3) for k, v in ratio[c].items()} for c in ratio}; print(out["price / index, average of the two legs"]); (HERE / "where.json").write_text(json.dumps(out, indent=1) + "\n")
