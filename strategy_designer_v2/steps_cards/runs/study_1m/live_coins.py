"""How much of the book's gain comes from coins the live bot does not trade? The replay's 25 coins less the live bot's 24 (6 are not in it).
Same positions, own costs, equal shares of the coins kept, scaled to a 20 % worst fall each. Nothing is chosen: a reading (so no leak).
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/live_coins.py"""
import contextlib, io, json
with contextlib.redirect_stdout(io.StringIO()):
    from cost_by_year import *
BOT = {c["symbol"] if isinstance(c, dict) else c.replace("USD", "") for c in json.load(open(HERE.parents[3] / "trading-bot/portfolios/v8_24coins/portfolio.json"))["coins"]}
c = own(small); k = lambda s: s.replace("USDT", "").replace("USD", "").replace("1000", ""); out = {}
all_ = sorted(x.coin.unique()); keep = {"25 research coins": all_, "the 19 the live bot trades": [a for a in all_ if k(a) in BOT], "the 25 less ZEC": [a for a in all_ if k(a) != "ZEC"], "the 6 it does not": [a for a in all_ if k(a) not in BOT]}
for n, C in keep.items():
    d = book(c, x.coin.isin(C)); l = T.line(d); out[n] = {"coins": len(C), "yearly": l["yearly"], "sharpe": l["sharpe"], "sharpe from 2025": l["sharpe from 2025"], "sum by year, bps of the coin's account a day": {int(y): round(float(g.mean() * 1e4), 2) for y, g in d.groupby(d.index.year)}}
    print(n, C if len(C) < 7 else "", out[n])
(HERE / "live_coins.json").write_text(json.dumps(out, indent=1) + "\n")
