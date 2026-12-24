"""Direction 23: what the bot's order costs, all in, on each place beside Kraken at the same minute.   VENV_PYTHON venues/cost.py      -> venues/cost.json, venues/by_coin.csv
Written before the pictures were read together (2026-12-24; I had seen one test picture and one of OKX's X-Perps, enough to expect the order below). A cost: no strategy, no gain.
- COST A SIDE, bps = the place's published taker fee for the smallest customer (FEE, with its page below) + the average price paid beyond the middle, buying and selling averaged. Sizes 25, 250, 2,500, 25,000 USD.
- The live bot's 24 coins (portfolios/v8_24coins), each weighted by its share of the money the bot's replay traded in 2024 (bot_positions_from_2022.csv.gz, column `traded` only); LINK, SHIB, SOL, UNI, XLM have none there: the
  average weight. Beside: every coin the same weight.
- SAME MINUTE, SAME COINS: a place is compared with Kraken only on the pictures and coins both have; the share of the weight a place cannot serve (no contract; or a book too short for the size) is shown, never filled in.
- Error: pictures are 10 minutes apart and alike: the error is taken over hours.
- IN MONEY: finding 12 (`STUDY_1M_RUN.md`: 4 bps +76 % a year, 6 +68, 8 +61, 9.5 +55, 12 +40, 16 +21), straight lines between; Kraken = 9.5 paid; a place's difference with Kraken is added to 9.5. An order of size, not a promise.
- A PLACE IS CHEAPER if its cost at 250 USD is under Kraken's by over 1 bp and by more than 2 errors. It is USABLE only if its own pages let a customer from the European Union in.
- Also the full hour (the picture at :00, when the bot trades) beside the others; and the check: middle prices over 1 % from Kraken's are left out.
- CORRECTED before the full table (2026-12-24, 12:25 UTC): the weights, the turnover and the net position first read the replay to 2026-08, reserved dates included (sizes, no gain); now 2024 alone.
KNOWN LIMITS: one morning, 24 December, a thin day; a place's trouble at a violent hour is not seen; a resting order's fee is lower everywhere, but finding 5 says waiting costs more than it saves.
- FUNDING IN MONEY (added before the full table, after seeing the 90-day rates): the bot is long and short; what a dearer place costs it a year = (rate there - rate at Kraken) x its average net position in 2024 (bot_positions, column `held`,
  at the replay's natural size). Beside the trading difference x the money it trades a year (column `traded`). Both in % of the account at that size, so the two can be added.
FEE (taker, maker, bps) and where it is written: Kraken 5, 2 (support.kraken.com, EEA fees article -> fee schedule; finding 22) | OKX X-Perps 5, 2 (okx.com/en-eu/help/okx-x-perps-eea-fees-overview) | Hyperliquid 4.5, 1.5
 (hyperliquid-docs/trading/fees) | dYdX 5, 1 (docs.dydx.xyz/concepts/trading/rewards) | Deribit 3.5, 1.5 | Bitget 6, 2 | KuCoin 6, 2 | Gate 7.5, -1 (these four: the public list of contracts of their own interface) | OKX's world contract: 5, 2, not
 offered in the EU."""
import json
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; SIZES = [25, 250, 2500, 25000]; FEE = {"Kraken Futures": 5, "OKX X-Perps": 5, "Hyperliquid": 4.5, "dYdX": 5, "Deribit": 3.5, "OKX": 5, "Bitget": 6, "KuCoin": 6, "Gate": 7.5}; K = "Kraken Futures"
LIVE = "AAVE ADA ALGO ATOM AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LINK LTC NEAR SHIB SOL TRX UNI XLM XRP".split()
def weights():
    d = pd.read_csv(HERE.parent / "bot_positions_from_2022.csv.gz", usecols=["day", "coin", "traded"]); w = d[d.day.str[:4] == "2024"].groupby("coin").traded.sum().reindex(LIVE); w = w.fillna(w.mean()); return w / w.sum()
year = lambda bps: float(np.interp(bps, [4, 6, 8, 9.5, 12, 16], [76, 68, 61, 55, 40, 21]))
def load():
    d = pd.DataFrame([json.loads(l) for l in (HERE / "books.jsonl").open()]); bad = int(d.error.notna().sum()) if "error" in d else 0; d = d[d.mid.notna()].copy(); d["t"] = pd.to_datetime(d.t).dt.tz_localize(None).dt.floor("min")
    k = d[d.place == K].set_index(["t", "coin"]).mid; r = d.mid / k.reindex(pd.MultiIndex.from_frame(d[["t", "coin"]])).to_numpy(); r = np.where(r > 100, r / 1000, r); d["gap"] = 1e4 * (r - 1); far = d[np.abs(d.gap) > 100]; d = d[np.abs(d.gap) <= 100]
    for i, z in enumerate(SIZES): d[z] = [(a[i] + b[i]) / 2 if a[i] is not None and b[i] is not None else np.nan for a, b in zip(d.buy, d.sell)]
    return d, bad, far.groupby(["place", "coin"]).size().to_dict()
def compare(d, w, z, only=None):
    x = d[d.coin.isin(w.index)]; x = x[only(x.t)] if only else x; X = x.pivot_table(index="t", columns=["place", "coin"], values=z); out = {}
    for p in FEE:
        if p not in X: continue
        c = [q for q in w.index if q in X[p] and q in X[K]]; a, k = X[p][c], X[K][c]; ok = a.notna() & k.notna(); W = ok * w[c]; s = W.sum(axis=1); keep = s > .3; f = lambda y: ((y.where(ok, 0) * w[c]).sum(axis=1) / s)[keep]; A, B = f(a) + FEE[p], f(k) + FEE[K]; g = (A - B); h = g.groupby(g.index.floor("h")).mean()
        out[p] = {"cost": round(float(A.mean()), 2), "Kraken, same coins and minutes": round(float(B.mean()), 2), "difference": round(float(g.mean()), 2), "error": round(float(h.std() / len(h) ** .5), 2) if len(h) > 1 else None, "hours": len(h), "pictures": int(keep.sum()), "weight served, of 100": round(100 * float(s[keep].mean()))}
    return out
if __name__ == "__main__":
    d, bad, far = load(); w = weights(); one = pd.Series(1 / len(LIVE), LIVE); out = {"from": str(d.t.min()), "to": str(d.t.max()), "books": len(d), "refused or failed": bad, "over 1 % from Kraken, left out": {f"{a} {b}": n for (a, b), n in far.items()}, "bot's weights": {str(z): compare(d, w, z) for z in SIZES}, "same weights": {str(z): compare(d, one, z) for z in (250, 2500)}, "at the full hour, 250": compare(d, w, 250, lambda t: t.dt.minute == 0), "at other minutes, 250": compare(d, w, 250, lambda t: t.dt.minute != 0)}
    for p, r in out["bot's weights"]["250"].items(): r["a year, % (finding 12)"] = round(year(9.5 + r["difference"])); r["CHEAPER"] = bool(r["difference"] < -1 and r["error"] is not None and r["difference"] < -2 * r["error"])
    f = HERE / "funding.csv"
    if f.exists():
        q = pd.read_csv(f); q = q[(q.days >= 85) & q.coin.isin(LIVE)]; P = q.pivot(index="coin", columns="place", values="a long paid, % in 90 days"); out["funding, a long, % a year, same coins as Kraken"] = {p: {"there": round(float((P[p][c] * w[c]).sum() / w[c].sum() * 365 / 90), 2), "Kraken": round(float((P[K][c] * w[c]).sum() / w[c].sum() * 365 / 90), 2), "coins": len(c)} for p in FEE if p in P for c in [[i for i in P.index if np.isfinite(P[p][i]) and np.isfinite(P[K][i])]]}
        b = pd.read_csv(HERE.parent / "bot_positions_from_2022.csv.gz", usecols=["day", "coin", "held", "traded"]); b = b[b.day.str[:4] == "2024"]; n = b.groupby("day").coin.nunique(); net = float((b.groupby("day").held.sum() / n).mean()); turn = float((b.groupby("day").traded.sum() / n).mean() * 365 * .82); F_ = out["funding, a long, % a year, same coins as Kraken"]
        out["all in, % of the account a year, against Kraken"] = {"bot's average net position": round(net, 3), "traded a year, times the account": round(turn, 1), **{p: {"trading": round(-r["difference"] * turn / 100, 2), "funding": round(-(F_[p]["there"] - F_[p]["Kraken"]) * net, 2)} for p, r in out["bot's weights"]["250"].items() if p in F_ and p != K}}; print("all in", json.dumps(out["all in, % of the account a year, against Kraken"]))
    (HERE / "cost.json").write_text(json.dumps(out, indent=1) + "\n"); m = d.groupby(["coin", "place"])[SIZES].mean().round(2); m.to_csv(HERE / "by_coin.csv"); print({k: v for k, v in out.items() if k in ("from", "to", "books", "refused or failed", "over 1 % from Kraken, left out")})
    for z in ("25", "250", "2500", "25000"): print("\n", z, "USD"); print(pd.DataFrame(out["bot's weights"][z]).T.to_string())
    for k in ("at the full hour, 250", "at other minutes, 250"): print("\n", k, {p: (r["cost"], r["Kraken, same coins and minutes"]) for p, r in out[k].items()})
    print("\nsame weights, 250:", {p: (r["cost"], r["Kraken, same coins and minutes"]) for p, r in out["same weights"]["250"].items()}); print("\nfunding", json.dumps(out.get("funding, a long, % a year, same coins as Kraken"), indent=0))
