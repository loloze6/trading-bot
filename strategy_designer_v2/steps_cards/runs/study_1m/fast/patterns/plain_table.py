"""The plain table for the operator, made from results/*.json (no new result): VENV_PYTHON patterns/plain_table.py -> FOR_THE_OPERATOR.md"""
import json
from pathlib import Path
import beliefs as B, run_beliefs as R
HERE = Path(__file__).resolve().parent; N, O, F, W = "nothing", "too few cases", "a little, the opposite way; the cost eats it", "a little; the cost eats it"
T = [("Chart figures", [("double", "Double top: sell. Double bottom: buy", N), ("shoulders", "Head and shoulders: sell. Upside down: buy", N), ("triangle", "Triangle: follow the side it breaks", N), ("flag", "Flag: after a pause, the move goes on", N),
      ("breakout", "New 20-bar high: buy. New low: sell", N), ("breakout_vol", "The same, with heavy volume", W + " (1 h)"), ("squeeze", "Calm before the storm: follow the break of a very narrow band", N)]),
     ("Levels", [("support", "Buy on a support, sell under a resistance", N), ("fib382", "Fibonacci 38.2 %: buy the pullback there", N), ("fib500", "Fibonacci 50 %", N), ("fib618", "Fibonacci 61.8 %", N), ("round_stop", "A round price stops the move", N),
      ("round_cross", "Once a round price is crossed, the move goes on", "nothing: at 1 h the opposite shows, but it is the bounce of thin trades"), ("cme_gap", "Bitcoin comes back to fill the weekend gap of the regulated futures", N)]),
     ("Candles", [("hammer", "Hammer: buy. Shooting star: sell", N), ("engulfing", "Engulfing candle: the move turns", F + " (1 h)"), ("doji", "Doji after a move: it turns", N), ("soldiers", "Three strong candles in a row: it goes on", N), ("inside", "Inside bar: follow the break", F + " (1 h)")]),
     ("Indicators", [("golden", "Golden cross: buy. Death cross: sell", N), ("rsi", "RSI over 70: sell. Under 30: buy", N), ("rsi_div", "The price makes a new high, the RSI does not: sell", N), ("macd", "MACD above its signal: buy, else sell", N), ("bollinger", "Outside the Bollinger bands: it comes back", N)]),
     ("Calendar and cycles", [("turn_month", "Buy the turn of the month", "passed, then failed its checks: not kept"), ("tuesday", "After a falling Monday, Tuesday rises", N), ("moon", "Full moon: sell. New moon: buy", N), ("months", "September falls, October rises", O), ("may", "Sell in May, come back in November", O),
      ("christmas", "Christmas rally", O), ("friday13", "Friday 13th brings bad luck", O), ("halving", "Buy after a halving, sell 18 months later", O), ("news", "Buy the rumour, sell the news (planned network changes)", N), ("alt_season", "Alt season: the small coins keep beating bitcoin", N), ("rotation", "Bitcoin rises first, the others follow", N)])]
def line(k, words, answer):
    r = [json.loads((HERE / f"results/{k}_{b}.json").read_text()) for b in B.SCALES[k]]; a = [o["believed"]["as decided"] for o in r]; j = lambda f: "<br>".join(f"{o['bar']}: {f(o, x)}" for o, x in zip(r, a)); pc = lambda v: f"{v / 100:+.2f}"
    A = [R.answer(o) for o in r]; assert (answer == O) == all(x.startswith("too few") for x in A) and (("cost eats" in answer) == any("fee eats" in x for x in A)) and (("passed" in answer) == ("works" in A)), (k, A)
    return f"| {words} | **{answer}** | {j(lambda o, x: o['moments'])} | {j(lambda o, x: x['right, of 100'])} | {j(lambda o, x: pc(x['gain a trade before costs, bps of its size']) + ' → ' + pc(x['after costs']))} | {j(lambda o, x: x['t'])} | {j(lambda o, x: o['opposite']['as decided']['t'])} |"
if __name__ == "__main__":
    assert sum(len(x) for _, x in T) == len(B.SCALES) and {k for _, x in T for k, *_ in x} == set(B.SCALES); L = ["""# Popular trading beliefs: do they pay? (days to 2021, 25 coins, real costs)

**None of the 34 is kept.** One passed the bar (the turn of the month) and failed the checks written before they were run. Two candles show a little the opposite way, too little for the cost.

How to read it
- **Gain a trade**: the average in % of the money in the trade, before → after the cost (0.19 % to go in and out, and the funding). Example: a double top at 1 h gains 0.62 % before, 0.42 % after.
- **How sure**: a gain can be luck. We asked for 3.6, because 165 tries give lucky lines; under it, the answer is "nothing": not shown, which is not a proof that it is false. So a large average gain
  over few cases (a triangle at 1 day: +7.2 %, 68 cases, 1.2) says little. "Opposite" is the same for doing the contrary.
- **Cases**: separate moments. Under 20: too few to tell.
- 1h, 4h, 1d: the bars the belief is read on. Supports, breakouts, golden cross, calm bands and doji were already tested by the research at 1 day.
"""]
    for g, x in T: L += [f"## {g}", "| Belief | Answer | Cases | Right, of 100 | Gain a trade, %, before → after | How sure (3.6 asked) | Opposite, how sure |", "|---|---|---|---|---|---|---|"] + [line(*b) for b in x] + [""]
    L.append("""## In words
- What bets on a **return** loses: RSI and Bollinger bands at 4 h and 1 day, supports at 1 h and 4 h. What **follows** (golden cross, breakouts, squeezes at 4 h) gains, not surely enough, and it is the trend the bot holds already.
- The turn of the month: +3.8 % a trade after costs, but it only buys, in years that rose. The date's own part is not sure enough (2.35, 2.5 asked), nor is it on Binance's prices (2.85).
- Not tested, for want of a rule its users agree on: Elliott waves, cup and handle, wedges, harmonic figures.
- The exact rules: `beliefs.py`. The full figures: `TABLE.md`.""")
    (HERE / "FOR_THE_OPERATOR.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
