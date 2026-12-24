"""A21, why Kraken's prices show it more weakly: other days, or other gains on the same days?   CACHE=DIR VENV_PYTHON fact_hot_kraken.py   -> fact_hot_kraken.json
Written after fact_hot.json (Binance 609 bps, 3.1 errors; Kraken 242, 1.1, cut at 0). Why this can't leak: as fact_hot.py."""
import json, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from fact_hot import C, Market, binance, kraken, split
from moving_fetch import OURS
now = ("2022-01-01", "2026-08-25"); B, K = Market(binance(OURS).rename(columns={"1000PEPE": "PEPE"})), Market(kraken()); fb, hb = B.stretches(now); fk, hk = K.stretches(now); out = {}
def nxt(M, d): a = M.avg; t = d + pd.Timedelta("0h"); s = 1e4 * (a.shift(-121) - a.shift(-1)); return s.reindex(d)
x = fb.assign(next=nxt(K, fb.index).to_numpy()); out["Binance's days and leads, paid at Kraken's prices, cut at 0"] = split(x, 0); y = fk.assign(next=nxt(B, fk.index).to_numpy()); out["Kraken's days and leads, paid at Binance's prices"] = split(y, 0)
near = lambda a, b: int(sum((abs((b - t).days) <= 1).any() for t in a)); out["stretches; of Binance's, how many Kraken begins within a day"] = [len(fb), len(fk), near(fb.index, fk.index)]; out["hot days: Binance, Kraken, both"] = [len(hb), len(hk), len(hb.index.intersection(hk.index))]
c = hb.index.intersection(hk.index); out["on days hot in both: link of lead and next, Binance, Kraken"] = [round(float(h.loc[c].lead.corr(h.loc[c].next, method="spearman")), 2) for h in (hb, hk)]; out["all hot days, link: Binance, Kraken"] = [round(float(h.lead.corr(h.next, method="spearman")), 2) for h in (hb, hk)]
out["lead on the common days: middle gap Kraken less Binance, points; same side of 0, of 100"] = [round(100 * float((hk.loc[c].lead - hb.loc[c].lead).median()), 1), round(100 * float((np.sign(hk.loc[c].lead) == np.sign(hb.loc[c].lead)).mean()))]
a = fb.assign(who="B"); far = [t for t in fk.index if not (abs((fb.index - t).days) <= 1).any()]; out["Kraken's stretches begun on other days: lead (points), next 5 days (bps)"] = {str(t.date()): [round(100 * fk.lead[t], 1), round(fk.next[t])] for t in far}; far = [t for t in fb.index if not (abs((fk.index - t).days) <= 1).any()]; out["Binance's stretches Kraken does not begin"] = {str(t.date()): [round(100 * fb.lead[t], 1), round(fb.next[t])] for t in far}
every = {}
for n, M, h in (("Binance", B, hb), ("Kraken", K, hk)):       # every hot day, errors from weeks: does not hang on where a stretch begins
    g = h.assign(s=np.where(h.lead > 0, 1, -1)); u, d = g[g.s > 0], g[g.s < 0]; w = g.index.to_period("W"); inf = np.where(g.s > 0, (g.next - u.next.mean()) / len(u), -(g.next - d.next.mean()) / len(d)); e = float((pd.Series(inf).groupby(w.astype(str)).sum() ** 2).sum() ** .5); every[n] = {"ahead, behind: bps, days": [[round(z.next.mean()), len(z)] for z in (u, d)], "difference, errors": [round(u.next.mean() - d.next.mean()), round((u.next.mean() - d.next.mean()) / e, 1)]}
out["every hot day, cut at 0"] = every; cols = [c for c in B.H if c in K.H]; print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
