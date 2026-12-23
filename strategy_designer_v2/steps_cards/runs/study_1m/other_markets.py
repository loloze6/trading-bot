"""Lead 4, the number of markets: Kraken Futures lists gold, silver, copper, oil, gas and two stock indices since 2025-12. Would the oldest known
rule on them, follow the trend, add to the bot? Our coins fall together; these markets need not.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/other_markets.py fetch | read
RULES, written before any result (2026-12-23):
- Markets: every commodity and stock index with a perpetual on Kraken Futures and more than 20,000 USD traded a day: gold GLD, silver SLV, copper CPER,
  WTI USO, Brent BNO, gas UNG, S&P 500 SPY, Nasdaq 100 QQQ. Single stocks are left out: Kraken lists the ones that rose. Currencies: no volume.
- Prices: the funds' daily closes, dividends and roll costs included (Yahoo), minus the 3-month US rate: what a holder on borrowed money earns.
- One rule, the published one (time-series momentum): position = average of the signs of the past 21, 63 and 252 trading days' return, divided by the
  market's own swing (60 days), equal risk a market. Decided at a close, earned from the next one. Traded each day.
- Cost 9 bps of the money traded (fee 5, half the usual 5 bps spread, 1.5 for size). Extra funding above the US rate: 5 % a year on longs is shown beside.
- Beside the bot's replay (joined prices from 2022, spot before; paid costs, funding): a quarter of the risk to it (90-day swings known the day before).
- Worth proposing if: its own Sharpe is over 0.3 both to 2021 (2008 on) and from 2022, AND the blend gains 0.1 or more in both 2018-09 to 2021 and 2022 to 2026-08.
- Expected: own Sharpe 0.3 to 0.6, no link with the bot, blend 0 to +0.1. WRONG if under 0.3 in either period. One variant; holding them all, always
  long, equal risk, is shown beside as a second one.
Limits: funds are not the perpetuals (which trade day and night, and are 1 to 12 months old); no strategy of ours is tested here.
Why this can't leak: positions at a close use closes to that day; nothing after 2026-08-31 is fetched; a past close is not revised except for dividends,
which scale the past and leave every daily return unchanged."""
import json, os, subprocess, sys, time
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); CACHE = Path(os.environ["STUDY_CACHE"]); M = ["GLD", "SLV", "CPER", "USO", "BNO", "UNG", "SPY", "QQQ"]; END = "2026-08-31"
def fetch(s):
    u = f"https://query2.finance.yahoo.com/v8/finance/chart/{s}?period1=1104537600&period2=1788220799&interval=1d&events=div"
    for i in range(6):
        r = subprocess.run(["curl", "-s", "-m", "60", "-A", "Mozilla/5.0 research-client", u], capture_output=True, text=True).stdout
        try: q = json.loads(r)["chart"]["result"][0]; break
        except Exception: time.sleep(10 * (i + 1))
    d = pd.Series(q["indicators"]["adjclose"][0]["adjclose"], index=pd.to_datetime(q["timestamp"], unit="s").normalize()); return d[:END].dropna()
def lines(X, W):
    r = X.where(W.shift(1).notna()); return (W.shift(1) * r).sum(axis=1) - 9e-4 * W.fillna(0).diff().abs().sum(axis=1).shift(1).fillna(0)
sh = lambda z, n=252: round(float(z.mean() / z.std() * n ** .5), 2)
if __name__ == "__main__":
    f = CACHE / "other_markets.csv"
    if sys.argv[1] == "fetch":
        P = pd.concat({s: fetch(s) for s in M + ["%5EIRX"]}, axis=1).sort_index(); P.to_csv(f); print(P.notna().sum().to_dict(), P.index[[0, -1]]); print({s: str(P[s].first_valid_index())[:10] for s in P}); sys.exit()
    import capacity as cp, replay_days as rd, traded as T
    P = pd.read_csv(f, index_col=0, parse_dates=True); P = P[P.SPY.notna()]; rf = P.pop("%5EIRX").ffill() / 25200; X = P.pct_change(fill_method=None).sub(rf.shift(1), axis=0); print("largest daily moves", X.abs().max().round(2).to_dict())
    C = (1 + X.fillna(0)).cumprod().where(P.notna()); v = X.rolling(60, min_periods=60).std() * 252 ** .5; ok = P.notna() & C.shift(252).notna(); n = ok.sum(axis=1)
    tr = sum(np.sign(C / C.shift(L) - 1) for L in (21, 63, 252)) / 3; out = {}; B = {}
    for name, w in (("trend", tr), ("always long", tr * 0 + 1)):
        W = (w / v * .1).where(ok).div(n.replace(0, np.nan), axis=0); r = lines(X, W)["2008":]; r2 = r - (W.shift(1).clip(lower=0).sum(axis=1) * .05 / 252)["2008":]; B[name] = r
        out[name] = {"sharpe 2008 to 2021": sh(r[:"2021"]), "sharpe from 2022": sh(r["2022":]), "with 5 % funding on longs": [sh(r2[:"2021"]), sh(r2["2022":])], "by year": {int(y): sh(g) for y, g in r.groupby(r.index.year)}, "each market, 2008 to 2021 | from 2022": {s: [sh((W[s].shift(1) * X[s]).dropna()[:"2021"]), sh((W[s].shift(1) * X[s]).dropna()["2022":])] for s in M}}
    a = T.priced(rd.load().assign(bar="x").set_index("bar", append=True)); b = T.priced(T.parts()["joined"]); bot = pd.concat([a[:"2021"], b])
    for name, r in B.items():
        r = r.reindex(bot.index).fillna(0); k = pd.concat({"bot": bot, "o": r}, axis=1); vol = k.rolling(90, min_periods=30).std().shift(1); z = (k / vol).dropna(); mix = .75 * z.bot + .25 * z.o; wk = k.resample("7D").sum()
        out[name]["beside the bot"] = {"correlation, 7-day sums": round(float(wk.bot.corr(wk.o)), 2)} | {p: {"bot": sh(z.bot[s], 365), "blend": sh(mix[s], 365)} for p, s in (("2018-09 to 2021", slice(None, "2021")), ("2022 to 2026-08", slice("2022", None)))}
    print(json.dumps(out, indent=1)); (HERE / "other_markets.json").write_text(json.dumps(out, indent=1) + "\n")
