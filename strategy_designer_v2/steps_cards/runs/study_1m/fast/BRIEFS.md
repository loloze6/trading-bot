# Second wave: three directions for faster bets (2026-12-23)

Asked by the operator (2026-12-23, 23:30 Paris): "because it is the strategy found so far. What i am convinced: pattern and prices follows a fractal approach. If we increase the trading frequency we could increase our profit gain possibility. [...] There are several strategies theories that we have not exploited at all: machine learning, sentiment and crowd emotions/cognitive shortcuts. So no dead end here only a step back and a larger vision."
Each direction is worked by its own session, conducted by the study session (`../../STUDY_1M_RUN.md`), which checks and merges.

## Business objective
Find a bet, decided every 15 minutes to 1 day, first of all every 1 to 4 hours, that **pays after real costs and is unlike what the bot holds**. That is the first milestone. 2 % a day is the operator's direction, not a pass mark.

Known at the start (finding 27; the design session's table):
- Being right just to pay the cost: 53 % of the time at 24 h, 57 % at 4 h, 65 % at 1 h; only 51, 53, 55 % when acting only before the largest fifth of the moves. So **knowing which moves will be large matters as much as their direction**.
- A coin's last hour partly reverses: 10 bps a dollar traded, against 9.5 paid, 4.6 one hour late (to 2021).
- Our hourly strategies earn 15.6 bps a dollar traded; the daily ones 37.8.

## Rules, the same for the three
1. **Judge everything with `fast.py`** (read its header first; `test` proves it). Coins, costs (9.5 bps each way), funding, one-bar delay and the measures asked are in it.
2. **Years to 2021-12-31 choose.** Never load, print or plot a price, return or signal's result after it. `panel()` stops there.
3. **Write the rules and the bar before each result**, in the script's header, committed before the run. **Count every variant** (a parameter, a threshold, a coin list, a way: each is one).
4. **The bar to 2021**, after costs, all of these: (a) t at least 2.5 for up to 7 variants tried in the direction, 2.9 for up to 30, 3.3 for up to 100, 3.6 for up to 300, 3.9 for up to 1,000; (b) one bar late it still earns after costs; (c) Sharpe above 0 in at least 3 of the 4 years 2018 to 2021. The bar is never lowered after a result.
5. **2022-01-01 to 2026-08-31 is read once, for ONE final candidate of the direction, only after it passes the bar, and only after the study session answers yes** (send it the candidate, its figures, its variants count, the exact command). Then `panel(bar, final=NAME)`. It holds if Sharpe after costs is at least 0.5 and it still earns one bar late. Days after 2026-08-31 are never read.
6. **Data that starts after 2021** (forced closures 2022-03, open positions 2023-03): not read before the operator agrees a split. Proposed: to 2024-12-31 choose, 2025-01-01 to 2026-08-31 once.
7. **No lookahead**: a short "why this can't leak" note in each script; an outside feed is read at the time it was published, plus the time to fetch it (its card in `common/data/`).
8. **Prices of 2016 to 2021 are Kraken spot's: thin.** Before believing a gain at 1 hour or less, check it on Binance's own spot candles (public archive data.binance.vision, from 2017-08; `../fetch_binance_daily.py` shows how); a gain on Kraken spot alone is the bounce of thin trades. `panel_from(close, bar)` judges other closes.
9. A dead end is a step back, never a conclusion: say what was looked at, what was not, what comes next.

## Boundaries (the operator's, through the design session)
- Work only on your branch, named in your launch message. Commit and push often: containers restart. Nothing goes into the working branch or master. No pull request.
- Never touch the live bot, `trading-bot/portfolios/v8_24coins` or `v28_24coins`, the host, or any key. No order is sent, ever. If you see a secret, stop and say so without repeating it.
- Do not change shared code (`trading-bot/`) nor `fast.py`: if it is wrong or lacks something, tell the study session.
- Free data only. Nothing private (name, email, project) sent outside; user agent "research-client". The 4 final coins (ICP, CVX, QNT, MANA) are never read.
- Do not contact other sessions than the study session. Open no session of your own.
- `CLAUDE.md` applies: business first, simple, plain words, short tables, counts, rules written before results. No trial ledger. Large data stays outside git; results and scripts are small.

## Set-up (about 10 minutes)
```
python3 -m venv /root/venv && /root/venv/bin/pip install -q -r trading-bot/requirements.txt scikit-learn lightgbm
cd trading-bot && /root/venv/bin/python tools/join_kraken_prices.py          # local_data/joined/, about 30 s
cd ../strategy_designer_v2/steps_cards && /root/venv/bin/python -W ignore runs/study_1m/fast/fast.py test
```
4 cores, 15 GB. A command over 2 hours is stopped: make long work resumable, in parts. `git status` is slow here (1.9 million files): `git status -- <your folder>`.

## What to write, and when
- Your folder `runs/study_1m/fast/<direction>/`: scripts, small results, and **`RUN.md`**: state, what was tried with its numbers, the variants count, what failed, what was not looked at, next step.
- **Messages to the study session (`send_message`, `@parent`)**: short, tables, plain words. At each step back, and in any case: a first one by **2026-12-24 08:30 Paris (07:30 UTC)**; first results by **2026-12-24 16:00 Paris (15:00 UTC)**. For each result: how often right, on which moves, gain a trade after costs, trades a day, Sharpe and t, one bar late, what it adds beside the bot, the variants count.
- After that you go on for as long as a next step is worth it; say at each step back what you would try next.

## Direction 1: `scales`, the same pattern at every scale
Question: **do the daily patterns we confirmed also exist at 4 h, 1 h and 15 minutes, their time scaled down, and do they pay there?**
- First measure, without any strategy: does a coin's price behave alike at each scale (follow-through or reversal after a move of N usual moves, N bars later, at 15 min, 1 h, 4 h, 1 d)? One table answers how far "fractal" is true.
- Then the confirmed daily patterns (the families most held in the replay, `orchestration/combine/portfolios/v28/honest.held.json.gz`, their plans in `04_backtest/`), written simply, their lengths in bars kept, at each scale. They were confirmed on all years, 2022 on included: say so with every result.
- **Which moves will be large**: a simple forecast (recent swing, hour of the day, day of the week); how well it ranks the next 1, 4, 24 hours to 2021. Then the patterns used only there. Share this measure early: direction 2 can use it.
- Then scales together: a small-scale entry inside a larger-scale state.
- 15-minute candles: Kraken's quarterly archives (`trading-bot/tools/extend_kraken_hourly.py` reads their 60-minute files; the 15-minute ones sit beside) or Binance's.

## Direction 2: `learning`, machine learning
Question: **does a model that weighs many small signals at once, on all coins together, say enough about the next 1 h to 1 day to pay the cost?**
- Walk-forward: trained on the past only, retrained at a fixed rhythm, with a gap between training and test at least as long as the horizon. The test pieces joined together are the result.
- Simple first: a regularised linear model, then boosted trees. The size of the next move and its direction are predicted separately. A trade only when the expected gain passes the cost.
- Signals from prices and volumes first (moves and swings over several lengths, position in the range, hour and day, the coin against the others, BTC's last move, volume), then what the crowd direction finds. Few settings, fixed in advance: each model, horizon, signal set and threshold rule is a variant.
- First table: how much of the size, and of the direction, is predictable at 1, 4, 8, 24 hours. Test on random labels: the whole chain must then give nothing.

## Direction 3: `crowd`, emotions and mental shortcuts
Question: **do people's known errors leave a trace we can read live and be paid for?**
- Start from the theory, one line each: the error, who makes it, who pays, what it leaves in the data, over which time. Then rank them by what our data can show to 2021, and test the first ones: overreaction and panic, herding, anchoring on past highs and round numbers, selling winners too early, lottery-like coins, attention peaks, days and hours (weekends, nights, pay days), forced closures.
- Each error gives a prediction with its direction **written before** (not read from the data).
- Data: the cards of `common/data/` (crowd_mood, public_attention, news_coverage, funding, trade_count_and_size, takers_buying_against_selling, forced_closures, open_positions: rule 6 for the last two), their files or their free source. Many traces are in prices alone (round numbers, past highs, extreme days).
- `../outside.py` (14 signals over 20 days, nothing) does not close the subject: here the horizon is hours to days and the mechanism is named.
