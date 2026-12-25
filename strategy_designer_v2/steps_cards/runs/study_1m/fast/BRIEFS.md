# Second wave: the directions for faster bets (2026-12-23, added to the same night)

Asked by the operator (2026-12-23, 23:30 Paris): "because it is the strategy found so far. What i am convinced: pattern and prices follows a fractal approach. If we increase the trading frequency we could increase our profit gain possibility. [...] There are several strategies theories that we have not exploited at all: machine learning, sentiment and crowd emotions/cognitive shortcuts. So no dead end here only a step back and a larger vision."
Each direction is worked by its own session, conducted by the study session (`../../STUDY_1M_RUN.md`), which checks and merges.

## Business objective
Find a bet, decided every 15 minutes to 1 day, first of all every 1 to 4 hours, that **pays after real costs and is unlike what the bot holds**. That is the first milestone. 2 % a day is the operator's direction, not a pass mark.

Known at the start (finding 27; the design session's table):
- Being right just to pay the cost: 53 % of the time at 24 h, 57 % at 4 h, 65 % at 1 h; only 51, 53, 55 % when acting only before the largest fifth of the moves. So **knowing which moves will be large matters as much as their direction**.
- A coin's last hour partly reverses: 10 bps a dollar traded, against 9.5 paid, 4.6 one hour late (to 2021).
- Our hourly strategies earn 15.6 bps a dollar traded; the daily ones 37.8.

## Rules, the same for all
1. **Judge everything with `fast.py`** (read its header first; `test` proves it). Coins, costs (9.5 bps each way), funding, one-bar delay and the measures asked are in it.
2. **Years to 2021-12-31 choose.** Never load, print or plot a price, return or signal's result after it. `panel()` stops there.
3. **Write the rules and the bar before each result**, in the script's header, committed before the run. **Count every variant** (a parameter, a threshold, a coin list, a way: each is one).
4. **The bar to 2021**, after costs, all of these: (a) t at least 2.5 for up to 7 variants tried in the direction, 2.9 for up to 30, 3.3 for up to 100, 3.6 for up to 300, 3.9 for up to 1,000; (b) one bar late it still earns after costs; (c) Sharpe above 0 in at least 3 of the 4 years 2018 to 2021. The bar is never lowered after a result. **An idea whose data starts in 2020** (perpetual against spot): Sharpe above 0 in both 2020 and 2021, and in 2018 (from its first data) or 2019 by the same rule on another market that has them (decided 2026-12-24 before any such result).
5. **2022-01-01 to 2026-08-31 is read once, for ONE final candidate of the direction, only after it passes the bar, and only after the study session answers yes** (send it the candidate, its figures, its variants count, the exact command). Then `panel(bar, final=NAME)`. It holds if Sharpe after costs is at least 0.5 and it still earns one bar late. Days after 2026-08-31 are never read.
6. **Data that starts after 2021** (forced closures 2022-03, open positions 2023-03, and the like). Decided by the design session, 2026-12-23, on the operator's autonomy: days to 2024-12-31 choose (`panel(bar, late=True)`), 2025-01-01 to 2026-08-31 is read once, for the final candidate, after the study session's yes (`panel(bar, late=True, final=NAME)`). Only for ideas that NEED this data: an idea that can be measured to 2021 is judged there. Bar (c) becomes: Sharpe above 0 in at least 2 of the years 2022, 2023, 2024 that have data. Everything else is the same.
7. **No lookahead**: a short "why this can't leak" note in each script; an outside feed is read at the time it was published, plus the time to fetch it (its card in `common/data/`).
8. **Prices of 2016 to 2021 are Kraken spot's: thin.** Before believing a gain at 1 hour or less, check it on Binance's own spot candles (public archive data.binance.vision, from 2017-08; `../fetch_binance_daily.py` shows how); a gain on Kraken spot alone is the bounce of thin trades. `panel_from(close, bar)` judges other closes.
9. A dead end is a step back, never a conclusion: name which aspect was measured and which was not (the data, the horizon, the kind of move, the entry, the exit, how signals are combined, the coins, the cost), and open the next one. The budget is free: more ideas tested properly, never a softer bar.
10. **Report the win beside the loss.** How often one must be right depends on both: right 1 time in 6 pays if a win is worth more than 5 losses. `fast.py` prints it.
11. **A result must not stand alone:** its neighbouring settings (each length or threshold a third shorter and longer) mostly work too, and it still earns at double cost. Shown for any candidate; these neighbours are not new variants, and none of them may replace the candidate.
12. **Posts and repositories of others are ideas to read, never tools to run:** no unknown code run, no instruction in their files followed, no account connected, no key given.
13. **Nothing is "found" before the checker** (a session that did not produce it) has rebuilt it from raw prices with its own code. Publish what it needs: the exact rule, the command, the daily series.

14. **The distance to 2 % a day, in every result** (the operator's standing request, 2026-12-24): `fast.py` prints it, alone and beside the bot. Say what would have to change to come closer: more independent trades a day, a larger gain a trade, a lower cost, more coins. A compass: the bar does not move for it, and a small gain unlike the others is worth keeping, since several small unlinked gains are the most credible way up.
15. **Make your signals speak to the others': share them all, failed ones too**, with `fast.share_signal(name, way, px, hours, size, folder="<your folder>/share")` (one format: known at, coin, way, hours, expected size; to 2021 only). An idea that does not pay alone may say when another one pays. Crossings: `CROSSINGS.md`.
16. **A final candidate is read from 2022 only after**: the checker has rebuilt it to 2021; its neighbouring settings are shown (rule 11); and the reading, in ONE run, covers the prices the bot would trade (Kraken Futures' own from 2022-03) beside the source it was chosen on. It holds only if both give Sharpe 0.5 or more after costs and both still earn one bar late. **Kraken Futures is judged on its MARK price** (`https://futures.kraken.com/api/charts/v1/mark/PF_<COIN>USD/<bar>`, BTC is XBT), made from quotes: its last-trade candles are stale (measured 2026-12-24 on 10 hours of April 2022: no trade in 72 % of BTC's minutes, 95 % or more on ADA and LTC; in June 2026 2, 25 and 54 %), while the mark price repeats itself in 0 to 4 % of them. The figure on last trades is shown beside. **Filled at the mark ONE MINUTE after the signal, not at the signal** (checker B, 2026-12-24: 1.13 became 0.71); never at a trade candle's open, which is the old trade (direction 11).

17. **Our 25 coins flatter the years to 2021** (direction 1, 2026-12-24: they were picked as coins alive in 2026; inside the 25 most traded of each day, ours earned about 1.2 to 2 times more a dollar than the others). So a candidate chosen on them is also run, unchanged, to 2021, on **the 25 coins most traded at the time**, dead ones in (`scales/at_the_time.py`, `merged` and `members`). It goes to its final reading only if there its Sharpe after costs is at least 0.5 and it still earns one bar late. Not a new variant. (A rule on 15-minute bars: the same list, its own candles.)
18. **The recent-years mode, for new ideas only** (exception of 2026-12-24, `../../STUDY_1M_RUN.md`): choose on 2022-01-01 to 2024-12-31, with rule 4's bar for t by number of variants, gain one bar late, and each of the 3 years above 0; show the result to 2021 where data exists. Then the checker rebuilds it, and only after my yes it is read once on 2025-01-01 to 2026-08-31: Sharpe 1.0 or more on Binance and on Kraken's mark, above 0 one bar late and without its 20 best days. Never the 28-day ranking, the waiting orders, the learning model, nor their close variants. **Never print, plot or load into a choice a result from 2025 on.** A coin is in only from the day it was listed, and rule 17's list of coins most traded at the time comes beside our 25.
**From 2026-12-24, 11:15 Paris (the operator, through the design session): why, before whether. Rules 19 to 21 lead; for new work they replace the choice of years of rules 4, 6 and 18.** In the operator's words: "What I care about is WHY. What was investigated and found. The observations behind. [...] iteratively find areas to deep investigate inside that could lead to observed facts re-usable."
19. **Observe first, on the recent years:** 2022-01-01 to 2026-08-31, the hard years (2022, 2025, 2026) first, EACH YEAR SHOWN APART (`fast.panel(bar, observe=True)`). The price, written on each result: these years prove nothing alone. A rule that comes out of it is judged on coins not used to find it, then on paper going forward. **The days since 2026-09-01 are read by no one:** `common/path_to_live.md` keeps them for the final test only; whether a frozen rule may be read on them once is the operator's decision, asked in the 20:00 report of 2026-12-24. Never read a day after 2026-08-31 before that. The rules already read stay closed; the facts under them may be used. Say how many cells were looked at, and what as many shuffled ones would show. **Give each EVENT one vote, not each hour, not each coin** (`cells`: the same falls gave +65 bps counted by coin and hour, and -13 to an account); and divide a vote only by what is known at that hour (`calm`: coins that fall later in the day are not known yet).
20. **The output is a fact, not a verdict.** Each one goes in `FACTS.md`: one line, its size and its error, years and coins, WHY it happens (measured, or "guess"), where it stops, what it can serve, the file. A direction ends with a fact and the next question it opens, never with "closed". What did not pay is told by what was seen under it. Write your new facts at the end of your own RUN.md in the same columns; I copy them into the register. Read the register before starting: others' facts are yours to use.
21. **The compass is one product: gain a day = net gain a dollar traded x dollars traded a day / the account.** Give BOTH factors for every result, not only a Sharpe. For 2 % a day: 0.01 % net needs the account traded 200 times a day, 0.05 % 40, 0.10 % 20, 0.20 % 10. A small net gain is not a failure: say how many dollars could go through it. Cost by coin and year: `spread/by_coin.csv` (BTC 5.2 bps a side, GRT 26), never one cost for all coins in a fast idea. Coins that move most for their cost, usual daily move over the cost in and out: DOGE 27, SOL 26, UNI 24, ETH, INJ, AAVE, LINK 23; at the other end ATOM 9, GRT 8 (the design session, 2026-12-24).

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
- **Git ignores every folder named `results/`**: what is there is lost with your container. Put what must stay in another folder (`tables/`, `judged/`), and check with `git ls-files <your folder>` that it is on your branch. The result of a final reading is committed and pushed in the same minute.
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
- Start from the theory, one line each: the error, who makes it, who pays, what it leaves in the data, over which time. Then rank them by what our data can show to 2021, and test the first ones: overreaction and panic, herding, anchoring on past highs, selling winners too early, lottery-like coins, attention peaks, days and hours (weekends, nights, pay days), forced closures.
- Each error gives a prediction with its direction **written before** (not read from the data).
- Data: the cards of `common/data/` (crowd_mood, public_attention, news_coverage, funding, trade_count_and_size, takers_buying_against_selling, forced_closures, open_positions: rule 6 for the last two), their files or their free source. Many traces are in prices alone (past highs, extreme days).
- `../outside.py` (14 signals over 20 days, nothing) does not close the subject: here the horizon is hours to days and the mechanism is named.

## Direction 4: `patterns`, pattern recognition and popular trading beliefs
The operator: "It is going also on pattern recognition, popular trading myths etc.."
- **First, what was already tested** (`runs/INDEX.md`, `common/idea_category.md`, `04_backtest/`, `strategy-research/`): not redone, except at a scale never tried.
- **A. Beliefs many traders act on**, each turned into ONE exact rule before it is measured: double top and bottom, head and shoulders, triangles, flags, breakouts; hammer, engulfing, doji; support and resistance; Fibonacci levels; golden and death cross; RSI above 70 or below 30; round numbers; the weekend gaps of the regulated bitcoin futures; "buy the rumour, sell the news"; months and days said good or bad; the halving cycle; alt season; full moon. Three possible answers: it works, the opposite works, nothing. **Read both ways, each way a variant.**
- **The full list, its rules, its scales and the bar for that number of tries are committed before any result is read. The whole table is published, failures included.** A belief with too few cases to tell (the halving: 2 or 3) is said so, not judged.
- **A figure is known only when it is confirmed, from closed bars**: a double top at the break that confirms it, never at its second top. Each figure's code has a test that adding later bars changes nothing before them.
- **B. Patterns found by the machine**: the current price shape against past ones (nearest neighbours, groups of shapes), scaled by the coin's own swing so that one shape is recognised at 15 min, 1 h, 4 h and 1 d. Compared with past shapes only, whose outcome was already over. Test on random outcomes: it must give nothing.

## Who does what, where directions meet
| Subject | Direction | The others |
|---|---|---|
| Follow-through or reversal after a move, by scale; which moves will be large; 15-minute candles | 1 scales | read its table and code |
| Round numbers, chart figures, RSI, gaps, months, days, moon | 4 patterns | 3 leaves them out |
| Past highs as an anchor, panic, herding, lottery coins, attention, nights and weekends as moments of thin crowds | 3 crowd | 4 leaves them out |
| Entries and exits as limit orders, one-minute candles, fills | 5 limits | the others show "at the maker cost, only if filled" (`fast.py` prints it) and tell the study session which ideas fail on the fee alone |
| Any signal that shows something to 2021 | the one that found it | 2 learning may add it, counted as a variant |
| Listings, delistings, scheduled announcements, unlocks | 6 events | - |
| Gaps between the perpetual's price and spot, funding as a signal | 7 premium | 3 leaves funding out |
| After a very large day or hour, does THIS coin have a habit (go on, turn back) that predicts its next case | 3 crowd (6 events for known events) | - |
| Twin coins, the gap between two of them | 9 twins | - |
| Exits: stops, trailing exits, targets, time limits; "win big, lose small" (Turtle) | 10 exits | 4 keeps plain breakouts as a belief; 5 the limit exits |
| Earning from the size of a move, whatever its way | 8 size | 1 forecasts which moves will be large, 8 trades them |

**Results at the maker cost** (all directions): `fast.py` prints them, marked ONLY IF FILLED. They pass no bar: an idea that needs them goes to direction 5.

**Sharing code and signals:** a piece useful to another direction goes in your folder's `share/`, with a line in your `RUN.md` (what it gives, its unit, why it can't leak); tell the study session, which checks it and merges it into `study-1m-20261223`, from where the others take it: `git fetch origin study-1m-20261223 && git merge --no-edit FETCH_HEAD`. Sessions do not write to each other.

## Direction 5: `limits`, strategies made of limit orders
The operator: "Consider also if the fees are eating the profit we could lower it by taking maker order. Btw, the possibility to have strategies on limit orders instead of market order is also something unexploited".
Question: **does a strategy whose entry is an order waiting for the price to come to it pay, counted on the orders really filled?**
- Known: resting an order to execute signals that FOLLOW the move costs more (finding 5: 11 to 20 bps against 8.4), because the price leaves. A signal that expects a RETURN wants the price to come: not tested.
- Why it matters: 2 bps a side instead of 9.5. On hourly moves (0.63 % on average) one must be right 53 % of the time to pay the cost, not 65 %.
- **First, the fills, before any strategy.** A simulator on one-minute candles, in your folder (`fast.py` does not simulate fills), with its tests:
  1. a limit order is filled only when the market trades THROUGH it (beyond by at least one tick; show also beyond by 2 bps), never on a touch;
  2. an order placed at a bar's close can be filled from the next minute only;
  3. inside a minute, the worst order of events: entry, then the protection before the target;
  4. an order is a promise at the price known when it was placed; if the price is already beyond it at that time, it is a market order at the market cost;
  5. random entries with the same distances must lose about the cost: if they earn, the simulator is wrong.
- Which market's minutes stand in to 2021 (Binance, public archive): say it, and check that the fills agree with Kraken's. **One exception to rule 2, for this check only**: Kraken Futures' one-minute candles of 2022-03 to 2022-12 beside the stand-in's, to compare WHICH ORDERS ARE FILLED; no gain is computed or shown on them. Extended 2026-12-24 to 2026-06-01 to 2026-08-31, fills only, since Kraken's minutes of 2022 were nearly empty.
- Costs: maker 2 bps; every market entry or exit 9.5 bps (what the live bot really pays, all included), and beside it 5 bps plus half the coin's spread (`../depth.jsonl`); funding.
- Always beside a result: the share of orders filled, the gain of the filled ones, and what the missed ones would have made.
- To try, in this order: the last hour's partial reversal (finding 27) entered at a limit; a fast fall bought or rise sold at a level set beforehand (distance in recent swings, past low or high); the ladder (a few small orders at growing distances); the exit at a limit target, with a market order for the time limit or the protection; our own reversal strategies apart from the trend ones in `../maker.py`; quoting both sides of thin coins, a first estimate only from `../depth.jsonl`. Levels of forced closures: rule 6.
- The other directions' ideas that fail on the fee alone come to you through the study session.
- At the end, in words only: what the bot would need to run it (today it sends one market order an hour per coin). No build.
- A rule's bar, years and count are the same as for the others: the result judged is the daily return on all the money, filled orders only; write its daily series so the study session can put it beside the bot.

## Direction 6: `events`, dated events
Question: **does the price move in a predictable way around events known in advance or published at a known second?**
- Listings and delistings on large exchanges, large scheduled announcements (US inflation, central bank), scheduled supply releases, network upgrades, maintenance: the cards `listings_and_delistings`, `macro_announcement_dates`, `us_inflation_as_published`, `scheduled_supply_release`, `network_upgrades`, `venue_maintenance`, `dates_fixed_by_rule` of `common/data/`.
- For each kind: the time it was PUBLISHED, how many cases to 2021, the move before, at once, and in the 1, 4, 24, 72 hours after; what is left for a bot that acts one minute, then one hour, after publication. Few cases: say so, do not judge.
- "Buy the rumour, sell the news" is direction 4's; share your dates with it.

## Direction 7: `premium`, the perpetual against spot
Question: **does the gap between a perpetual's price and spot, or its funding, say where the price goes in the next hours, or pay by itself?**
- A gap says who is in a hurry, buyers or sellers, with borrowed money. Prediction written before: an extreme gap closes, and the crowd's side loses (its opposite is a variant too).
- Data to 2021: Binance's perpetual and spot candles and its premium index (public archive, from 2019-09 / 2020), Bitfinex or BitMEX if reachable; the cards `perpetual_premium`, `funding`, `us_buyers_premium`, `korean_buyers_premium`, `price_of_leverage`. The bot trades Kraken Futures: a Binance gap is a signal, not a price it can have.
- Three uses: the gap as a signal of direction; as a condition for the bot's own bets; between coins (long the cheap, short the dear).

## Direction 8: `size`, the size of a move, whatever its way
Question: **size is easier to forecast than direction: can it be turned into money without knowing the way?**
- The bot trades futures only, no options. So: two stop orders around the price before an expected large move, the one hit is the entry; following the break only when a large move is expected; holding a bet longer or shorter with the size expected; and the reverse: fading moves when a small one is expected.
- An entry on a break pays the market cost and slips: 9.5 bps, and the fill at the worse of the level and the next minute's price. One-minute candles (Binance, public archive).
- Known: sizing the whole bot by its recent swing gained nothing (finding 6).
- Take direction 1's forecast when it is shared; until then the coin's swing of the last day and the hour of the day.

## Direction 9: `twins`, pairs of coins that move together (Gatev's rule on stocks, 2006)
Question: **when two coins that move together part, does the gap close, and does it pay after four trades?**
- The rule as published: over a past year, prices put on one scale, the pairs with the smallest distance; over the next months, when a pair's gap passes 2 of its usual swings, buy the cheap one and sell the dear one for equal money; close when the gap is back to 0 or at the end. Pairs chosen on past data only, renewed at fixed dates. Try it from 1 h to 1 d; same kind of coin (`common/coins.py` categories) or any.
- Cost: four trades a round trip, 38 bps at market, 8 at the maker fee (only if filled). Show the pairs that part for good, and what a time limit or a stop does to them.
- Dead coins matter here more than anywhere: a pair whose twin dies is the loss the rule hides. Binance's public archive holds the dead pairs (`../fetch_binance_daily.py`); on our 25 surviving coins the result is flattered: say so, and show both.
- Different from finding 29 (28-day ranking), which bet that gaps widen, and failed.

## Direction 10: `exits`, win big and lose small
Question: **the same entry can win or lose by its exit: which exits pay, measured for themselves?**
- First measure on the bot's own strategies to 2021 (their records in `04_backtest/`, the replay's holdings): after their entries, how the gain grows bar by bar, how far a trade goes against and for us before it ends, and what an exit earlier, later, trailing or at a target would have given. Our exits were hardly looked at.
- Then exits on RANDOM entries: an exit alone cannot create a gain where the entry has none; if it seems to, the measure is wrong.
- Then the Turtle rule exactly as written: in at the 55-bar high or low, stop at 2 average ranges, out at the opposite 20-bar extreme, at 15 min, 1 h, 4 h, 1 d. Check first what our breakout strategies already hold.
- Stops fill at the worse of their level and the next price; inside a bar, the stop before the target. Minutes where the order of events matters (`limits/share/` when it is there).

## Direction 11: `lag`, Kraken Futures behind the other markets
Question: **when Binance's price moves, does Kraken Futures' tradable price follow late enough, and by enough, for a bot that trades on Kraken only?** It is an effect of OUR venue, not a pattern of the coins: it need not have faded with the others.
- Data: Kraken Futures' one-minute candles, trades and mark (from 2022-03), Binance's perpetual one-minute candles (public archive). It starts after 2021, so rule 6 holds: 2022-03 to 2024-12 choose, 2025-01 to 2026-08 is read once.
- First a measure, no rule: after Binance has moved by x bps in 1, 5, 15 minutes, how far is Kraken's last trade, then its mark, from Binance (less their usual gap), and how much of it closes in the next 1, 2, 5, 15, 60 minutes? By year: if it is gone by 2024, stop there. By coin and by traded value.
- **The trap:** a last trade is not a price one can have. An old trade far from Binance is not a gain: the quotes have moved already. Judge on the mark price and on the first Kraken trade that comes AFTER the decision, never on the last one before it. The live bot's orders leave 16 to 28 seconds after the hour: assume one full minute.
- Then, only if the measure shows more than 15 bps left after a minute: one or two rules, written before, 9.5 and 15 bps a side, a bar by rule 4, one minute late.
- Not a race for speed: what needs less than a minute is not for this bot.

## Direction 12: `fade`, why the bot itself earns less each year
Question: **the bot's Sharpe went from 2.6 (to 2021) to 1.8 (2022-24), then 0.7 (from 2025): what of the fall is ideas chosen on flattering years, what is the market, what is cost, what is coins?** No new strategy, no choice, no portfolio: a measure, by strategy and by year.
- Read first `../../WHY_V8_STOPPED_EARNING_RUN.md`: what is there is known, do not redo it. The late years may be shown for the bot (they are already known), never used to choose.
- For each of the 15 strategies and each year: gain before costs a dollar traded, costs, funding, dollars traded, share of winning trades, size of the average win and loss. So: does the gain a trade shrink, or the number of trades, or do costs weigh more?
- The years the strategy was CHOSEN on against those it never saw (its record's folds): how large is the fall on the first unseen year? That part is the choice, not the market. Compare with simple untouched yardsticks over the same years (always long; the plain trend at 5, 20, 60 days; hour-to-hour and day-to-day follow-through; the average swing; how alike the coins move): did they fade alike?
- By coin: the same coins all along, or the ones listed later? By hour and day of week?
- End with a table that shares the fall among the causes, with how sure each line is, and what each implies for how the next strategies should be chosen.

## Direction 13: `delay`, how fast each gain goes
Question: **how much of each idea's gain is left when the order goes 1, 5, 15, 60 minutes after the bar closes?** It says which ideas an hourly bot can ever hold, and whether the bot loses by its own delay.
- One-minute prices (Binance's public archive; Kraken's mark from 2022-03). First the bot itself: its changes of position (`bot_positions*.csv.gz`), executed at 0, 1, 2, 5, 15, 30, 60, 240 minutes: gain before costs in bps a dollar traded, by strategy speed (1 h, 4 h, 1 d), 2016-21 and 2022-24. The live orders leave 16 to 28 seconds after the hour.
- Then each family of ideas of the night, failed ones too, from the shared signals (rule 15), to 2021 only for those already read later.
- The reverse too: does waiting ever pay (a better price some minutes later)? If so, by how much, in how many years, and does it survive 15 bps?
- End with one table: idea, gain at once, half-life in minutes, what is left after a minute less 9.5 bps.

## Direction 14: `positions`, who holds what
Question: **do the number of open contracts, the share of accounts long, and the swing that options expect say where the price goes in the next 4 hours to 5 days?** This data hardly exists before 2021: no session could judge it. Rule 18 holds.
- Free data: Binance's public archive `data/futures/um/daily/metrics/<COIN>USDT/` (every 5 minutes: open contracts, long against short of the large accounts and of all, buyers' share of trades); Deribit's public volatility index (`get_volatility_index_data`, BTC and ETH, no key). Check from which day each is complete, and at what time each row is really known: assume at least 5 minutes later. Rows revised or filled in later: say so. A "why this can't leak" note for each.
- Ideas, written before with their reason: price up with contracts up (new buyers) against price up with contracts down (sellers closing); the crowd far to one side; large accounts against small ones; a sudden fall of open contracts (forced closures seen directly, which direction 3 could only guess); options expecting more or less swing than what comes.
- As a signal alone, and as a condition on simple entries. At most 30 variants.

## Direction 15: `recent`, the simple families chosen on recent years
Question: **which of the simple ideas already written work in 2022-24, though they were set aside on the years to 2021?** Rule 18 holds.
- The families of directions 1, 4, 6, 7, 8 and 9 as they are written, with their settings, no new one: trends and reversals from 1 hour to 5 days, patterns, hours and days, gaps to spot, breaks after calm. Not those read after 2022 already. Leave out what a brief excluded for a fault.
- Write the list and its count BEFORE running. Many are tried at once: the bar for t follows the count, and add this check: how many would pass on the same list with the days shuffled in blocks of 20?
- Say for each kept one whether it also held to 2021. Say too whether, over the whole list, what worked to 2021 still works in 2022-24 (the link between the two t values): that alone tells how much the old years are worth for choosing.

## Direction 16: `filter`, which of the bot's own trades to take, and how large
Question: **the learning model's direction is not tuned again; can a model instead say which of the bot's own bets pay, and give them more or less money?** The trade is already decided and mostly paid for, so a small advantage could count more than in a strategy of its own.
- Known: direction 1's forecast of a move's size, as a condition, 2 variants, nothing; the bot earns most in agitation; the night's signals as conditions, nothing one by one. This asks them all together, once.
- Rows: the bot's bets (`bot_positions_to_2021.csv.gz`, `bot_positions_from_2022.csv.gz`), what was known when each was taken (its strategy, its age, the coin's and the market's last moves and swing, how many bets are open the same way, funding, the hour), and its gain after costs to its end. Teach on the past only, renewed every 3 months, with a gap as long as the longest bet.
- Rule 18: choose on 2022-24. At most 8 variants, written before, the simplest first (a table of averages by 3 things known, then one tree model). Total size held equal: the gain must come from choosing, not from betting more.
- The mark, fixed now: beside the bot as it is, at equal worst fall, Sharpe +0.2 or more, in each of 2022, 2023, 2024 not worse, still +0.1 with trades one bar late. Then the checker, then my yes, then once on 2025 to 2026-08: Sharpe at least +0.1, and not from one coin or one strategy. Say how likely a truly useful filter is to pass.
- The strategies were chosen on 2016 to 2021: their gains there are flattered, so say how the model does when it is taught only from 2022 on.

## Direction 19: `outlook`, the money at the end of 2027
Question: **what will the bot most likely have won on 2027-12-31, from which start and at which size?** For the operator's final report; no strategy, no choice.
- Days: the replay at paid costs, funding in (`bot_daily.csv.gz`, from 2022, already read), and 2018-21 beside (flattered). Draw blocks of 1 to 3 months. Three worlds, shown apart, never averaged into one figure: like all of 2022 to 2026-08; like 2025-26 only; the Sharpe halved (what a first unseen year gives, finding 33). A mix by kind of year may be added, its weights said (4 weak years of the last 9).
- Starts: 538, 5,000, 10,000, 50,000, 100,000 USD; and 538 with 500 or 2,000 USD added a month (money added is not a gain: count it apart). Gain falls with size as finding 9's capacity table says.
- Sizes: the live one, the size of a 20 % worst fall, half of the size that grows fastest (the ceiling), and that size itself to show why not.
- For each: the middle result, 1 in 10 worst and best, the worst fall on the way, the chance of losing half, the chance of 1,000,000 USD won. And the reverse: which start wins 1,000,000 with 1 chance in 2, in each world.
- One page of plain words and two tables. Test: with gains drawn at zero the middle result is no gain.

## Direction 20: `insurance`, being paid to insure others against swings
Question: **do people pay more for protection against swings than the swings turn out to cost, and is that gain unlike the bot's?** The bot is one bet, coins rise (finding 33). This gain has another reason: those who hold coins buy protection, someone is paid to give it. Our bot trades futures and cannot hold it today: this is a measure of what a wider bot could earn, nothing to build.
- Free public data, no key: Deribit's volatility index (BTC, ETH, from 2021-03) and its history of option trades (`https://history.deribit.com/api/v2/public/`). Rule 18: 2021-03 to 2024 choose, 2025-26 is read once, after the checker and my yes.
- First the plain measure: expected swing over 30 days against the swing that came, by month: how often and by how much is the seller paid? Worst months? Its link with the bot's months and with the coins' (`bot_daily.csv.gz`)? In falling months, does it earn or lose?
- Then a trade one could have made, from real option trades and not from the index: sell a call and a put at the money, 7 and 30 days, or one further out with the tail bought back; the price's risk removed once a day with the perpetual. Real prices paid by sellers, Deribit's fee, the spread, the hedge's cost. At most 6 variants, written before.
- **The trap:** small regular gains hide a rare ruin. Show the worst day, week and month, and what 2020-03, 2021-05, 2022-06 and 2022-11 did or would have done (2020-03: the index does not exist, use the swing that came). Money held as guarantee counts: gain on the whole money tied up.
- For the operator, in plain words: what it is, what it could add beside the bot at equal worst fall, what it would need (another exchange, who may use it, smallest order), what could go wrong.

## Direction 22: `elsewhere`, the bot's own strategies on markets that are not coins
Question: **do the bot's daily strategies, unchanged, earn on gold, oil, gas, stock indices, currencies?** Two answers in one. If yes, they rest on how people trade, not on coins rising, and the bot could hold bets that do not all live on the same rise (finding 33). If no, they are a bet on coins and must be sized as such. Nobody has ever run them there: EVERY year is unseen for these markets.
- Known: the plain trend rule on 8 of these markets: 0.46 to 2021, -0.05 from 2022 (finding 21). Kraken Futures has listed them since 2025-04 to 2026-08, thin.
- Markets, fixed before: gold, silver, copper, WTI, Brent, gas, S&P 500, Nasdaq 100 (`../other_markets.py`), the euro, the pound, the Swiss franc; and about 15 other indices and raw materials with free daily open, high, low, close and volume, as a larger sample of the same question. Single stocks are left out: today's list holds the ones that rose.
- Strategies: the daily ones the replay holds, code and settings untouched, the replay's weights; left out for a reason written before any result: those that need a Saturday or Sunday, coin funding, or a feed only coins have. Days: 2005 to 2024. A size "in the market's own swing" is kept as the strategy defines it. If a setting is an absolute move that suits coins (a fall of 10 % in a day), it will hardly ever trade: count it, do not change it; ONE variant, written before, rescales prices so that each market's usual daily swing equals the coins'.
- Cost 9 bps a side and 5 % a year of extra funding on longs shown beside. Wanted: Sharpe of the book by 5-year stretch, share of strategies above 0, its link with the bot, its months when coins fall.
- The mark, before looking: true elsewhere if the book's Sharpe is at least 0.4 over 2005 to 2024 and above 0 in 3 stretches of 4. For the bot: beside it +0.1 of Sharpe over 2022-24. Then only, after the checker and my yes, once 2025-26.

## Direction 23: `venues`, where the same trade is cheaper
Question: **what would the bot's own orders cost on other exchanges, all in?** The bot gives 76 % a year at 4 bps a side, 55 at 9.5, 40 at 12.
- Public data only, no account, no key: published fees for the smallest customer (waiting, at market), and live books of the same 24 coins, one picture every 10 minutes for some hours, on 5 or 6 places that offer perpetuals: cost at market for 25, 250, 2,500 and 25,000 USD, fee in, coins weighted as the bot trades, beside Kraken at the same minute; funding paid over the last 90 days beside Kraken's (a cost, no strategy).
- For each: who may open an account from the European Union according to its own pages, with the date and address of the page. "Not known" is a good answer. No advice to go round a rule. Risk in plain words (who holds the money).
- A place that refuses this machine is left there and said so.

## Direction 24: `dear`, leaving out the trades that cost more than they can bring
Question: **the cost goes from 5 bps (BTC) to 26 (GRT): would the bot earn more by asking a dear coin to bring more?** `../cost_by_year.py` holds the cost by coin and year.
- Two variants, written before: (a) a coin whose cost over the quarter BEFORE is over 1.5 times the middle coin's is left out for the quarter, its money shared among the others; (b) every coin's share divided by its cost of the quarter before, relative to the middle one, kept between half and twice. No threshold searched.
- Choose on 2022-24; the bot's 2025-26 are known, so they are shown and decide nothing. Mark: Sharpe +0.1 at the true costs in 2022-24, not less in more than one year. Beside: the same rules with the coins drawn at random (is it the cost, or just other coins?). It is a rule on coins, not a portfolio: proposed, applied by nobody.

## Direction 25: `falling`, earning when coins fall (fifth wave, asked by the design session on 2026-12-24)
Question turned round: **the target is the gain in the months when the average coin falls, not the Sharpe over all months.** Falling month: the equal average of the coins (the 25 most traded at the time) ends under its start; flat: within 5 % either way, shown apart. The definition is fixed here for all three parts. Months are few (20 of 36 in 2022-24): give the count and the error each time, and the gain in rising months beside.
- **(a) `falling/hedge/`, the market taken out** (session of direction 15): the bot, and the book of 106 effects in ONE version (`all24`, the only one above 0 each year), each with one opposite position sized on past days only (the link of the last 60 days, renewed weekly), once on BTC, once on the equal basket of the 25: 2 variants for each, no other. What is left in falling, flat and rising months, at what cost (the hedge's trades and funding in)? The 106 effects' one reading of 2025-26 is still unspent: one frozen book at most, after the checker and my yes. No other second look at 2022-24 for them.
- **(b) `falling/pool/`** (session of direction 17): among the 748 ideas, long and short sides APART, which earn in falling months? Choose on the falling months of the past years, judge on the falling months of the next unseen year, as in `choose`. With the side a shuffle: how many would look good by luck? Known: four nights looked for sells in falling markets (`../../WEAK_YEARS_RUN.md`, `../../SHORT_1D_RUN.md`), and asking an idea to earn in falling months gave +39 points in 2022 and 0 in 2025.
- **(c) `falling/half/`** (same session, after b): the book if half of its risk had to come from what earned in past falling months: gain a year at a 20 % worst fall, in each kind of month, against the book as it is. A measure by a fixed rule, not a portfolio.

## Direction 26: `record`, information that cannot be bought back later
Question: **what should be recorded from today on, so that in 3 months a question can be answered that past prices cannot?** A proposal on two pages, nothing built, nothing on the host.
- Read first `deploy/kraken_recorder/` and `strategy-research/tools/recorder/`: what is already recorded, since when, on which coins, how large, and is it used?
- For each candidate (Kraken Futures' book and trades, forced closures, Binance's or others' books, open contracts live, posts and announcements with the second they came out, options quotes): can it be had later for free (then do not record it)? Which question it answers, how many days before it says something (give the count and the error you expect), size a day measured on a real sample of minutes, cost, what breaks.
- End with ONE recommendation: what, which coins, how much disk, the question and the date of the answer.

## Direction 27: `savings`, what money and time do by themselves
The outlook (`outlook/outlook.py`) redrawn with money added each month: 0, 100, 300, 1,000 USD, from 538 and from 10,000, over 1, 3 and 5 years, in its three worlds, at the corrected cost (`../cost_by_year.py`: +47 % a year with 250 USD orders, dearer as orders grow). Money put in and money won apart. Then which lever counts most, one at a time, over 3 years: 100 USD more a month; 10,000 USD at the start; costs of 6 bps instead of 9.5; a size of 1.6 times today's; a second book as good as the bot and unlinked to it. One table, middle result and 1 in 10 worst.

## Direction 28: `queue`, was the patient order filled? (step 1 of `record/PROPOSAL.md`)
Direction 5's paper orders (rules in `limits/live/patient.py`, unchanged) replayed on Kraken Futures' PAST order events, on the quiet coins where a day can be fetched: each paper order's place in the queue followed order by order, so a fill is proven. Coins, days (2024 to 2026, drawn with a written seed, agitated days in) and hours committed first. Cost of the whole operation, unfilled ones finished at market and included, against the market at once; 5, 15, 30, 60 minutes; calm and agitated apart; with and against the last hour's move. A cost, no gain of a strategy: 2025-26 may be read. If waiting saves less than 1 bp, the subject is closed and nothing is recorded.

## Direction 29: `depth`, does the order book say where the price goes in the next hours or days?
Question: **is there more money waiting to buy than to sell, near and far from the price, and does it say something that past prices do not?** Never asked: this data is not a past price. Rule 18, with less past: Binance's public archive `data/futures/um/daily/bookDepth/<COIN>USDT/` (money waiting within 1 to 5 % of the price, several times a minute, from 2023-01): choose on 2023-01 to 2024-12 (each of the TWO years above 0; bar t as rule 4), read once on 2025-01 to 2026-08 after the checker and my yes, on Kraken's mark a minute later.
- First the measure, no rule: the link of the imbalance (buyers' money less sellers', over the sum; at 1 % and at 5 %; its level and its change over a day) with the next 1 h, 4 h, 1 d, 5 d; what is left with the price's own last moves and the market taken out; and by kind of month (coins fall, flat, rise: Direction 25's definition), since a gain that does not live on rises is what is wanted.
- Then at most 12 variants, written before with their reason; coins against coins included (no bet on the market). At 9.5 bps a side, and 15.
- When is a row known? Count it one minute after its stamp; say so in a "why this can't leak" note; holes counted.

## Direction 30: `crash`, what the worst hours would really have cost the bot
Question: **in the most violent hours since 2022, what would the bot's own orders have been filled at on Kraken Futures, and how much of the account is that?** The operator must decide on a check before sending an order (finding 50): this says what it is worth.
- Hours, fixed before looking: the 12 hours since 2022-03 with the largest fall of the average coin and the 6 with the largest rise (2025-26 included: a cost and a safety, no strategy is chosen). For each, the bot's orders of that hour and of the next (the strategies' bar-by-bar records, as in `spread/`), at the size of a 20 % worst fall.
- From Kraken's past order events, at +20 s: what is filled under the order type's real limits (1 % from the best price, the second barrier at 20 % from the mark), at what distance from the mark, what is left unfilled and what it costs an hour later. In % of the account, hour by hour, against what the replay charged.
- Then the same with a check, three plain versions written before: no order when the best price is over 1, 2 or 5 % from the mark, tried again each minute for the hour. Entries and exits apart: an exit not made is a risk kept.
- End for the operator: is it worth building, for an account of 540, 10,000, 100,000 USD? Nothing built, no order.

## The deep digs (from 2026-12-24, 11:15 Paris; rules 19 to 21; one session each; observation first, rules only after)
What the market offers (the design session, 24 live coins): long on every up day and out otherwise 1.42 % a day (2022-24), 1.27 (2025-26); right every day both ways 2.76 and 2.63; 63 % of a coin's daily move is the common move; the best tenth of days holds half of all the rise; right 63 days in 100 on that ONE question gives 0.5 % a day, 90 gives 2 %. The first 1 to 16 hours of the UTC day say nothing of the rest (links -0.06 to +0.05).

### Dig 1: `rise`, the market's next rise as ONE question
All we found that speaks of all coins at once (learning's common bet, the order book, US buyers, the crowd's side, calm or agitated, a large 4-hour rise followed after a wait, BTC first, funding, open contracts): what does EACH say of the average coin's next 4, 24 and 120 hours, year by year 2022 to 2026? One table, same coins, same clock. Then: what do the days BEFORE the best tenth of days have in common, and before the worst tenth? Which of them do the signals see, which do they miss, and what was different on the days they were wrong? How unlike are the signals (their errors on the same days)? Last: traded on the 3 to 6 coins that move most for their cost, not on 25: right how many days in 100, and the two factors of rule 21.
### Dig 2: `calm`, quiet and flat markets, the bot's real enemy
Three facts agree: 149 bps a day earned while held in agitation and -2 in calm; 13 of 20 falling months above 0 and little gained in flat ones; the seller of insurance paid in 10 of the bot's 11 losing months. What do prices DO in calm: come back or go on, by scale (15 min to 5 days), coin, hour, year (2022, 2025, 2026 first)? How long does calm last, what ends it, can its end be seen? How large are the moves for their cost, on the coins that cost least? What does the bot hold then, and why does it earn nothing?
### Dig 3: `cells`, the net gain per dollar, cell by cell
The known effects (the 106, learning's sayings, the hourly strategies) crossed by the coin's move for its cost, the expected size of the move, the hour, the side: where is the net gain above 0 at each coin's own cost, by year 2022 to 2026, and how many dollars a day could go through it? The hourly trades by expected size gave Sharpe 0.09, 0.58, 0.82, 1.82, 1.73 to 2021: does it hold on 2022-26? Cells are many: how many good ones would shuffled days show? Is a good cell good again the next year? End with the map, and the product of rule 21 for what stands.
### Dig 4: `later`, why the later coins stopped paying
From 2025 the seven old coins rose 76 % and the later ones lost 62 %; the bot earned 37 bps a dollar on the old, 5 on the later. Who buys them (spot against perpetual, open contracts, funding, hours of the day, new supply unlocked), what do their moves follow (BTC, ETH, each other, nothing), did it change for all at once or coin by coin, at which date? Could it be SEEN beforehand from what was known then, and does the same sign say something of the coins of 2022?
### Dig 5: `book`, the order book in depth
The link is there (`depth/measure.md`: more buyers' money than usual near the price comes before a fall), its reason unknown: three guesses refuted. Look inside, 2023 to 2026: which side moves, before or after the price; at what distance (0.2, 1, 5 %); who it could be (it appears at round prices, at some hours, after forced closures, after a rise?); why weaker in 2024, and since; whether the few days that carry it have something in common.

### Dig 6: `outside`, what happens outside crypto
Dig `rise`: 20 signals made of price, volume, positions and options' fear saw nothing in the hard years; none carries what happens elsewhere. Observe, 2022 to 2026-08, each year apart: at which HOURS do the common moves of the hard years come (the US stock market's hours, its opening and close, the hours of announced figures, Asia, week-ends), and how much of a year's move is made in each? How much of the average coin's hour is the US stock index's, the dollar's, rates', at the same hour, and does any of them move FIRST (5 minutes, 1, 4, 24 hours before)? When the stock market is closed and reopens? Did this tie grow, and is it stronger in the hard years? Known: daily outside data, 14 variants, nothing kept (finding 8); announced figures in the hour after them, nothing (`events/`); the first hours of the UTC day say nothing of the rest. Free data only; say for each source when a figure was really known, its hour and its time zone (summer time). A source that refuses this machine is left there. The trap: a stock index's candle and a coin's candle stamped in two time zones make a perfect false signal: check the clock on a known sudden day (2025-04-09, for instance) before any table.

### Dig 7: `falls`, why do some shared falls come back, and others go on? (from the design session, 2026-12-24, noon)
(Corrected at 12:15: with the coins most traded at the time, dead ones in, the years are not nine of nine: 2022 -315 and 2026 -234 bps; read A23 whole.) The best fact of the study (A23; `design_check/`): more than two thirds of the coins agitated and down over 24 h, bought an hour later, held 24 h: +1.19 % (2022-26, 109 moments), +1.77 % (2018-21, 86). Three sessions, one folder `falls/`, one list of moments (`falls/moments.csv`, one line a moment, everything in it known at its hour). Observation first; each year apart; each moment counted once; every split counted; Kraken's mark a minute later where it exists.
- **(1) Why** (`calm`'s session): the moments one by one, LOSERS FIRST (2021-05-22 -23 %, 2018-01-16 -19.5, 2024-04-12 -18.4, 2024-07-04 -14.3). Known at the time: open contracts dropping (forced closures done or not), funding, perpetual against spot, order book, the US index in the same hour (A24: do the stock market's falls come back less?), day and hour, the market up or down over 30 days, bitcoin first or last. Four splits already read by the design session: none told apart in both periods.
- **(1b) A fight, or a slide?** (12:40, the design session): is it prices going down AND up again on the way (buyers already there) that announces the return, against a straight slide without buyers? At the sign: distance over the sum of hourly moves in the 24 h; size of the up hours inside the fall; dollars traded. One table, both periods, the time's coins, counted with the 27 readings before.
- **(2b) The use for the bot:** what did it earn or lose after the QUIET, straight falls, where the 8 worst cases are? Holding less there: gain given up, worst fall avoided, by year, and the size it would then allow at the same worst fall.
- **(2) Is the bot already in it?** (same session): its position and its gain in the 24 h after each moment. What is new is only what it does not hold.
- **(3) The wait** (`limits`' session): why about 12 hours before it comes back? If prices still go down inside those hours, buying orders waiting under the price get a better price and the 2 bps fee: by depth and by time, the unfilled ones counted, fills strict (`queue/`: read near "proven").
- **(4) Other scales** (`cells`' session): falls shared by a third to two thirds of the coins, or over 1, 2, 4, 6 hours instead of 24: does the same thing exist smaller and more often? For each scale: net gain a dollar, times a year, by year, 2018-21 beside. It is the only road from 23 times a year to many a month.
- **(5) How large** (same session): on the 3 to 6 coins that move most for their cost instead of 24; the worst case at each size.
- When a rule is frozen: written for a paper watch from that day (no order, nothing on the host).

### Dig 8: `crowd`, why does the market do worse when most accounts are long?
The best attested sign of the register (A14): the more of the accounts are long, the less the average coin gains next, one sign each year from 2021 to 2026, at 4 and at 24 hours; small. Beside it: A3 (the crowd sells what rises), A4 (coins against coins, only in months of rise). Observe, each year apart, 2022 first: WHO the crowd is (all accounts, large accounts, the size of their positions: three different files), WHEN it goes long (after which move, at which hours, in shared falls?), and what is left of the sign once the price's last moves are taken out: is it a fact about people, or the trend turned round? How long does it last (1 hour to 10 days), is it stronger at its extremes, when open contracts are high, when funding is dear (they pay to stay), in agitation or in calm, in the falls of A23 (do falls go on when the crowd buys them)? Coins against coins as well as the market. Then the two factors. Judges: coins not among our 25, and 2020-09 to 2021 for bitcoin. Each event one vote.

### Dig 9: `price_of_a_trade`, what would exist if a trade cost less? (from the design session, 2026-12-24 16:00)
Cost weighs most on what trades OFTEN, and that was never read at another place's cost (C14). Owner: `cells`' session. Folder `fast/price/`.
- What: learning (all states; only agitated with a large move expected, C12, the CHECKER's count), the 106 small effects netted, the bot's hourly strategies, the smaller shared falls (B22), the whole bot for comparison. Nothing re-chosen, nothing re-taught, positions as they are.
- **Table 1, one line a finding:** gain a day at 9.5, 8, 6.5, 5, 3.5, 2 bps a side; gain before costs a dollar; the cost at which it reaches 0; x traded a day; by year 2022 to 2026 at 8 and at 5. Then in words: KILLED BY COST (above 0 before costs beyond 2 errors) or EMPTY (not).
- **Table 2:** at Hyperliquid's and Deribit's own cost, coin by coin (`venues/by_coin.csv`, one thin morning: say it), only coins they list, against Kraken on the same coins.
- **Kraken's own fee table:** at what 30-day volume does the fee at market fall, by how much (its public page, date noted)? The bot trades about 56 % of the account a day at the 20 % worst-fall size: at what account does it reach each step, and what is that worth in bps and % a year?
- Beside each: filled one minute late at the mark, worst fall, and the largest account before its orders move the price. No order, no account; who may trade there is the operator's question.
- Why this can't leak: costs changed after the fact on fixed positions. Today's cost elsewhere is laid on 2022: say so on the table, it is "what a trade at that price would leave", not a past result.

### Dig 10: `failed_rise`, what does a coin market that falls ALONE reward? (same source)
From 2025 the bot's gain a dollar fell from 0.41 to 0.01 %, not by cost, number of trades or calm. Coins fell without the stock market (A24), rises did not last ten days (A11), bets against the last day still pay (B29). Owner: `book`'s session. Folder `fast/failed_rise/`.
- **What follows a rise that FAILS:** a coin closes at a new 20-day high, then back under that level within 3 days. The next 1, 2, 3, 5, 10 days, bought minus nothing, in three parts: whole move, the common move, the coin's own. 2022, 2025, 2026 first, then 2023-24, then 2018-21. Coins of the time, dead ones in. One vote a day of signal, not one a coin. Beside it, what follows a high that did NOT fail, and an ordinary day of the same year.
- **The same for the market itself** (average coin; bitcoin): few cases, count them.
- **Why the bot's shorts earn little:** (1) do shorts not pay (a plain short on the same coins and days, by year), or (2) were its strategies written on rising years (share of its ideas that sell; year of their choice; gain of its shorts beside the plain short, after costs and funding received or paid)? Known: ideas chosen on falling months found a side, not a skill (finding 48, D5); F5 pays in falls and two judges refused it.
- Known danger: a squeeze (one coin x 40 in two weeks took F5's account). Give the worst single case, and what it costs at a 1 % bet.
- Observation first, no rule. State what you expect before you look; count every cut. Two factors at the end.
- Why this can't leak: the failure is known at the close that goes back under; entry one minute later at the mark where it exists.

### Dig 11: `second_book`, does anything written FOR other markets pay, unlinked to the bot? (24 December, evening)
A second book as good as the bot and unlinked is worth more than any other lever (finding 45), and none exists. Tried: the published trend rule on 8 markets (finding 21: 0.46 to 2021, -0.05 since) and the bot's own coin strategies (finding 51: -0.70). **Never tried: ideas written for those markets.** Owner: `scales`' session. Folder `fast/second_book/`.
- **Ideas, a closed list of at most 12, each with its published source and its reason, written before any price:** for instance stock indices bought after sharp falls or weak closes and held a few days, turn of the month, night against day, trend over many markets at several lengths, carry where it can be read, commodity seasons. The rule as published, no setting tuned. Every one counted.
- **Prices:** `elsewhere/`'s 26 funds and its rules (days without trade, rate paid), free data only.
- **Years:** chosen on what exists to 2021; read once 2022-01 to 2026-08. An idea older than its publication is judged on the years AFTER it as well.
- **Marks, before:** to 2021 after 9 bps a side t 2.5 or more counting the 12; then from 2022 above 0 and link with the bot under 0.2; beside the bot by `size/mix.py`'s rule +0.2 of Sharpe.
- **Can it be held?** which of these markets the bot's exchange lists (finding 21: gold, silver, copper, oil, gas, S&P 500, Nasdaq 100), their real cost and funding, and the size they bear. An idea that only lives on markets one cannot trade there is a fact, not a candidate.
- Two factors for each. Why this can't leak: rules fixed by their publication; each day's decision reads closes to that day only, filled at the next open (the same close shown beside).

- **Closed one idea at a time (finding 62), then opened once more (18:50, the design session): one variant, number 14, the BOOK** of all 8 ideas true before costs to 2021, equal risk, orders netted, the two ideas of hour used only to time orders; at flat 9 bps and at Kraken Futures' real costs; read from 2022 only if it reaches 0.86 to 2021. If not, closed for good.

### Dig 12: `forced`, WHY does the market come back after a shared fall?
The best fact (A23, B19) has a guess for a reason: sales that must be made. If true it can be SEEN, and it would lead to other moments of the same kind. Owner: `cells`' session. Folder `fast/falls/forced/`.
- **Look at the forced sales themselves:** which free archives give them (exchanges' liquidation files, market orders sold in bursts, open contracts by 5 minutes, prices of the perpetual far under spot for minutes)? Say first what exists, by exchange and from which date.
- **The prediction of the guess, written before:** the more of the fall made by forced sales, the more it comes back, and the sooner. Its rivals: (a) anything that falls that much comes back (size alone); (b) buyers who wait for 24 h closes; (c) luck of few cases. What would each show?
- One list of moments (`falls/moments.csv`), one vote each, 2018-21 where data exists, 2022-26, by year. Known already and not to redo: open contracts, funding, crowd, order book, depth of the fall, slide or fight: nothing told them apart (A29, `falls/RUN.md`); violent ones come back more (B26); it comes back where dollars keep being traded (B25).
- **If the guess holds:** where else do forced sales happen without two thirds of the coins falling (one coin, one exchange, an hour)? How often, how much, two factors. If it does not: say so, the fact stays without a reason.
- Observation, no rule.

### Digs 13 and 14, one session, the same data: gains that ask for no forecast (from the design session, 24 December 20:55)
All that was tried asks where the price will go; it is either rare or dies of cost. Never tried: BETWEEN two exchanges, in seconds. On record: `lag/` (C9) read minutes only, "under 3 bps left after a minute", under a minute named as not looked at; `queue/`, `limits/` (C8, G1) waiting orders that did not know they were being run over. Owner: `queue`'s author. Folders `fast/follow/`, `fast/quote/`. **A measure: no rule, no order, no live connection, no key, nothing on the host.**

**First, before any figure, the note on CLOCKS, the leak of this dig:** how each source stamps its time (exchange or receipt, milliseconds or seconds, order event or trade), how the two are aligned, checked on the data itself (does either "follow" by a constant?), and what an error of 1 second does to every figure. If the clocks cannot be trusted to a second, say it, and only what survives 1 second either way is written as seen.

**Data:** Kraken Futures' past order events (`queue/`, `spread/`: rebuild the best prices and sizes shown), Binance's public perpetual trades. Days drawn by a written seed, 12 a year in 2024, 2025, 2026 (to 2026-08-31), agitated ones in and said. Coins: BTC, ETH; GRT, CRV, LDO, INJ, ATOM. More coins only if the reading asks for it.

- **Dig 13 `follow`.** After Binance moves by 5, 10, 20, 50 bps within 1, 5, 30, 60 seconds: where are Kraken's best bid and ask, how long until they are there (median, slowest tenth), by coin, calm and agitated, each year apart. What could be TAKEN: the price really shown 1, 2, 5, 10 seconds after Binance's print, up to the size shown, 5 bps of fee in; the way out paid the same way, at times fixed beforehand. One vote a move, moves of the same minute counted once.
- **Dig 14 `quote`.** Quoting both sides around Binance's price, withdrawn 0.5, 1 or 2 seconds after it moves: spread shown, trades that hit each side a day, in number and dollars, the price 1, 10, 60 seconds and 10 minutes after each fill against us. A fill must be PROVEN (`queue/`: behind all that was there). 2 bps of fee for a waiting order; what is left in hand is got rid of at market and paid for.
- **Two factors, and the ceiling:** net bps a dollar x dollars a day that really pass, in USD a day for accounts of 540, 10,000 and 100,000.
- **Kraken's limits, from its public pages:** messages a second, minimum order, minimum time, conditions of a maker programme: could such quoting be done at all from an ordinary account, and from how far away (the host's distance in milliseconds, from public knowledge)?
- **Expected (the design session, before):** 13 eaten by the 10 bps of fees on large coins, something left on small ones in agitated minutes; 14 positive before the queue, small in dollars. The owner writes its own beside it. Say which happened.

### Dig 15: `families`, does a FAMILY of strategies have a memory, when one strategy has none? (from the design session, 24 December 22:35)
Known: one strategy's past says nothing of its next (-0.21, B12); yet since 2025 the families that buy falls and the week-end ones kept their gain while the trend part and the hourly ones lost it (B11, B12). The portfolio's rules see strategies one by one. Owner: `calm`'s session. Folder `fast/families/`.
- **Families written before looking, from what each strategy's RULE says**, not its name nor its result: follows a move, buys a fall, sells a rise, weekday, hourly, other. The judge is the 573 daily ideas ever tried (B13), not the held ones alone; the hourly ones beside, as far as they exist.
- **Observation:** gain a year by family, 2018 to 2026, costs in, one hour late as in B13; the link of a family's last 6, 12 and 24 months with its next 12, one vote a family-year, its error (few votes: families move together; say how many are truly separate).
- **The answer to 2024 alone comes first:** the families were noticed on 2025-26, said beside every figure with those years in.
- What each answer means: a link above 0 = weights by family can use it; none = the split of 2025-26 is luck or a change nobody could see, and equal weights stay.
- **Only if the link to 2024 passes 2 errors:** ONE variant, frozen, weights each year from the past only, against today's rules, 2018-26, better in both periods. It would be a question for step 10's rules, never a portfolio made by hand.
- Danger: ideas were WRITTEN and confirmed knowing 2018-25 (B13): a family that did well may have received more ideas later. Count ideas by date of writing if the files say it.

### Dig 16: `lasting`, what does the learning model read that is still there minutes later? (same source)
G8: the first minute takes 2.7 of 15.7 bps. The model was taught from the signal's own price, so it learns first what vanishes. Owner: `learning`'s session. Folder `fast/learning/lasting/`.
- Same model, same 40 signals, same way of teaching, no setting changed. Only the TARGET: from the price 5 minutes after the signal, over the next 4, 12 and 24 hours. **3 variants, counted.**
- Is what is left larger, does it turn less money over, which signals carry it (shares, by year)?
- Judged filled 5 minutes late, each coin's own cost, by year 2022 to 2026; two factors; beside the bot by `size/mix.py`. **Mark, before: +0.2 of Sharpe beside the bot, and 2025-26 above 0.** Also on the coins of the time, dead ones in.
- To 2021 first, as the model was: a variant that does not pass there is not read later. **The years from 2022 have been read with this model already** (once at its final reading, then by state and cost): these three are not blind, say it beside each figure; a pass would be a candidate for days to come only.

### Dig 17 `band` and count 18 `hourly` (from the design session, 25 December 02:35; both after v28/v8)
- **17, could v28 trade less for the same gain?** Done on daily closes (finding 6, `../buffer.py`): a band of 10, 25, 50 % spares 0.3, 1.6, 5 % of the dollars and changes nothing. Not seen: trades inside a day. **Observation only,** on the checker's bar-by-bar positions of 2025-01 to 2026-08: share of v28's net dollars in adjustments under 10, 20, 30 % of the coin's usual size; orders undone within 1, 4, 24 hours, from which bars; what they bring after cost beside the large ones. The three variants (no order inside a band of 10, 20, 30 %) ONLY if a band could spare more than 10 % of the dollars; mark then: better net in 2022-24 and in 2025-26, 2 errors over all.
- **18, no variant: what do v28's 8 hourly strategies (28 % of its weight) bring,** by year, net, on the bot's coins and the alike ones, beside the rest of v28? The 104 hourly ideas lost 7 years of 8 (B37). These 8 were chosen among them: read them on days not used to choose them as far as possible, and say what cannot be. The answer goes to the portfolio's rules, never to a cut by hand.

### Dig 18 `pull`: would a standard rule, written without looking at them, have weighed the hourly strategies right? (from the design session, 25 December 05:20; replaces count 18)
v28's lead over v8 before costs is real (+149, error 49; finding 74); its 8 hourly strategies make six tenths of its costs. Cutting them by hand is forbidden, and seen after their loss. Owner: the author of `choose/` and `families/`. Folder `fast/pull/`.
- **The candidate, the usual remedy for a best-of-many record:** pull each idea's expected gain towards the average of ALL ideas of its kind ever tried, failures included, the more so when its record is short or noisy. Kinds = the bar only (1h, 4h, 1d). The strength of the pull is computed from the years before by the usual formula (the spread between ideas against the noise of one), never set by us.
- **Say FIRST where an expected gain enters today's rules.** The replay's weights are equal risk (`judge_rule`, "erc"), the record decides who enters: if so the pull changes who ENTERS, not the weights. Take the one place where it fits, write why, change nothing else. If it fits nowhere without a second change, stop and say it.
- **ONE variant, frozen.** The portfolio rebuilt from the past only, as the replay without hindsight does, 2018 to 2026-08, against today's rules: own costs, one netted order a coin, the mark where it exists, at equal swing; the bot's coins and alike ones; paired, by year. Every strategy, coin and window accounted for by `later/two/complete.py` BEFORE anything is read.
- **The answer to 2024 alone comes first:** the question was born from 2025-26. Mark: better net in both periods, 2 errors over all.
- **Known, to be written in the expectation:** `choose/` found that no rule for choosing beats another, nor keeping every idea, by more than its error (daily ideas), and that about 24 starting years would be needed. So a pass is unlikely even if the rule is right; what CAN be read is whether hourly ideas picked by today's rules did worse, after being picked, than daily ones, and by how much the pull would have foreseen it (the reason, not the race).
- If it fails: say what today's rules would then need. Shared code is not touched: the rule stays in the folder; it would be the operator's decision. The checker rebuilds it.

### Dig 19 `opposites`: the bot and its opposite held together (from the design session, 25 December 16:40; priority over the rest; the events session, author of `later/held/`)
**Why:** findings 82 to 86 say that choosing, sizing and a hedge do not make our pool earn in 2022, 2025 and 2026: the pool is one bet, coins that rise and go on rising. Fact F5 (bitcoin held, the other coins sold) earned in each of the five years (41, 6, 39, 90, 28 %), link with the bot -0.41. It was refused ALONE: one coin (RAVE) took the account, 2021 lost 96 %. Not asked then: both held together, and the short set again each day.
**Observation first (1 to 3), then ONE rule (4).** Folder `fast/opposites/`.
1. **The one coin.** The short as it was (units held a month) against a fixed small share of the account set again each day: RAVE and the 20 worst coin-months of all lists, both ways, at prices and moments one could trade (Binance hours: the worst hour inside the day too). Then 60, 100, 200 coins of equal small share: what can the single worst coin take? What the daily resetting costs (fees by coin, `spread/by_coin.csv`, and the money it gives up when a coin falls steadily).
2. **The bad years.** 2018 to 2021 month by month, the pair together: the bot = the whole replay of finding 82 (its days from the size session), v8 beside it (information: its strategies were chosen later). The short leg's size by a rule known at the date (its own past swing), never by us. The worst 20 days of the PAIR.
3. **What it costs to hold:** funding of the sold coins by year and in the worst weeks; fees and spread on the coins Kraken Futures lists; coins that could not be sold; coins removed from the exchange (at what price does the short end?).
4. **One rule, marks written before:** the coins of the time, dead ones in; places 101 to 160; the coins Kraken lists. It passes if the pair beats the bot alone by 0.2 of Sharpe over 2018-26 AND in 2022-26 on EACH list, the pair's worst fall is not deeper than the bot's at equal swing, and no single coin takes over 3 % of the account.
5. **Say plainly what a pass would prove:** 2022-26 was already seen (8 versions), 2018-21 lost: neither is unseen. A pass is a candidate for days nobody has read, not a result to trade.
**Expected (the design session):** 1 removes the ruin, 3 takes a third of the gain, 2 decides; one chance in three to pass over all years. **Expected (the study session):** daily resetting brings RAVE from 41 points to under 10, and gives back part of the gain, as cutting back did (version 6: 0.97 for 0.95); 2021 stays bad for the pair; one chance in five.
The four final coins are never read. Nothing after 2026-08-31. The checker follows from the start: it receives the rule before the numbers.

### Dig 20 `carry`: what funding earns by itself, with no bet on the price (from the design session, 25 December 20:00; the events session; checker B from the start)
**Why:** funding was read here only as a signal (direction 7) or a cost. Nobody asked what it pays by itself: the coin held on spot, its perpetual sold for the same amount, the seller receives the funding. The design session's first look (stored rates, no price, no cost): BTC and ETH, half each, % a year 2020 to 2026: 22, 34, 2.5, 8, 12.5, 5, 2.3; the 5 best payers changed each month do no better since 2022.
**Observation first**, folder `fast/carry/`:
1. **The bot's idle dollars.** Can the dollars that stand as margin BE the bitcoin and ether held, sold by the same amount on Kraken Futures, while the bot trades on the same margin? Kraken's public rules: coins taken as collateral, their haircut, conversion or interest when a loss is in dollars, limits; what happens when the price doubles, or halves in a day. Margin left for the bot at its live size on its worst days. Numbers, not words. Public pages only: no key, no account, no order.
2. **What the pair really gives:** Kraken's own rates where they exist against the stand-in; spot fee and spread to enter and leave; the gap between spot and perpetual on the worst days, at the hour (its true fall); by year.
3. **The honest comparison:** what dollars at rest earn elsewhere (US short rate by year; what Kraken pays on idle dollars or stablecoins, and to whom). The pair is worth only what is above.
4. **Beside the bot:** link with v8 and the replay, by year, hard years first; same worst fall; for 540, 10,000 and 100,000 USD (smallest orders).
5. **Two exchanges, one coin:** is the funding of Kraken, Binance and Hyperliquid different enough, long enough, to hold one against the other? A count only; who may use them from France is not known.
**Mark, written before:** above the dollar interest by 2 points a year in each of 2022, 2025, 2026 and over all, all costs in, no day worse than -1 % of the account. One form: BTC and ETH, half each, never changed.
**Expected (design session):** 2022 and 2026 miss; at most 0.01 to 0.03 % a day. **(Study session):** the short rate (about 2 % in 2022, 4 to 5 % in 2023 to 2025) takes nearly all of it: under 0 above interest in 2022, 2023, 2025 and 2026; over 0 in 2020, 2021 and 2024 only. If parts 1 and 3 kill it, stop there.
Two traps: funding rates known at the hour they are paid, not before; a year's average hides the weeks when the seller pays. Nothing after 2026-08-31 for the results (public rules and fees of today may be read).

### Work 19 `whole`: the 215 incomplete common records made again in full (from the design session, 25 December 08:55; finding 76, topic 84)
Every "confirmed" idea and every portfolio stands on these records. **It comes before any new idea.** Four sessions, one part each: `fast/whole/jobs.csv` (made by `plan.py`): A patterns' session, B learning's, C scales', D premium's; about 15 hours each, group 1 about 6.
- **What:** each record IN FULL, all its coins and windows, by `orchestration/common_record/helper/common_record.py` as it is on study-1m-20261223 (its own calls of the engine, step 5's measure, step 6's check): same plan, same config, today's warm-up and price files, `PRICE_SERIES` as those records were made (spot). No code changed. `--register --keys-file` takes a list of keys; it does not run again a result that exists.
- **Where: a COPY of the repository outside the working clone** (a second clone or worktree of the commit), with the old results of your keys removed IN THE COPY only. The shared records folder is never written on any branch: check with `git status` before each commit.
- **Order:** group 1 (held by v8, v28 or its replay), then 2 (confirmed and profitable then), then 3 (failed one of the two then); inside a group, as listed.
- **Before a record counts: complete** (`pull/complete.py`'s check: each coin-window asked is there, or absent with a reason of the engine's own rule), and **its first proof:** on the coin-windows the old record had, the new one gives the same days (gap 0, or the difference said: prices or code changed since? that is a finding, tell me at once).
- **Expected outcomes, committed before you open any answer:** how many of your group's step 5 and step 6 answers will turn, by bar and by direction.
- **Commit, on your branch, summaries only:** `fast/whole/<part>.csv`, a line a record: key, bar, asked, present, reasons, step 5 then / now (answer, t), step 6 then / now (answer, Sharpe), same days or not, seconds; and one compact copy a record (day, coin, gain after the engine's costs, position at the previous close, share traded; gzip) under `fast/whole/days/<part>/` **only if the whole part stays under 60 MB**, else say its size.
- Both ways count: ideas wrongly confirmed AND ideas wrongly refused (a coin at 0 also hides a good idea).
- **The four final coins (ICP, CVX, QNT, MANA) are never read, committed results included:** every search or comparison NAMES the coins and folders it reads (`coins.common_record_coins()`), never "all but". A search too wide printed four of their results this morning.
- Watch the disk: delete each record's bulky files once its summary and copy are written; delete only what you made. The container can restart: commit after each record or every half hour, and be able to go on from where you were.
- **When group 1 is done, write to me at once;** then every 6 hours. The checker takes some at random.
- Nothing is decided from this: no portfolio, no status changed. Why this can't leak: the same rule, dates and warm-up as the records themselves; nothing after 2026-08-31.

## The checker
A session that produced none of the results. For each result that passes its bar, and any large number, it tries to break it: something known too early; a price or a fill that could not be had; coins or dates chosen after the fact; one coin, one month or a few days carrying it all; variants not counted; costs missing. It rebuilds the result from raw prices with its own code, without `fast.py`. Its answer: HOLDS or BROKEN, why, with the numbers of both.
It also checks rule 11: neighbouring settings, double cost, one bar late.
