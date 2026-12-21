# From the strategies' records to one target per coin

(Feature B.4 of stage 2, `02_bot_portfolio.md`; closed with the operator 2026-12-03. Words: `02_slice.md`,
`02_warm_up.md`.)

## Business objective, one question
**How much must the real account hold on each coin, so that it earns what the research's portfolio earns, while
every strategy decides exactly as in its backtest?**

## The words
| Word | Meaning |
|---|---|
| **A strategy's record** (on a coin) | the strategy's own small account on that coin, kept by the backtest's own code (`MockPortfolioInfo`, `MockExecutionHandler`, the Kraken futures costs), started at 1,000 USD at launch: its cash and the coins it holds. The strategy decides on it exactly as in its backtest. One record per strategy and coin (per instance, `02_warm_up.md`) |
| **Its real money** | weight × the coin's slice = weight × (the account's total ÷ N) (`02_slice.md`) |
| **Its scale** | its real money ÷ its record's value: how many real coins per coin of the record. Set once a day |
| **Its real holding** | its scale × the coins its record holds (bought +, sold short −) |
| **The coin's target** | the sum of the real holdings of the strategies on that coin, in coins |

## Why a record per strategy and coin (the discussion of 2026-12-03)
- The research never backtests a portfolio: it runs **one backtest per strategy and coin, each with its own account**,
  and combines them afterwards by their daily returns only (`combine.py`, rule 6). No account is shared between
  strategies or coins anywhere in the research.
- A strategy's allocation is not only its forecast: in the bot's decision chain
  (`TradingBot._process_symbol_candle_completion`), three steps depend on what the strategy itself holds now: the 0.2
  band (trade only if the change from its current allocation reaches 0.2), the holding period (its own last bet), the
  sizing band's remembered signal (its own last trade). The exchange shows only the coin's total, all strategies
  added: a strategy cannot read its own part there. Example: a strategy holds 60 % of its part and now asks for 50 %;
  its backtest compares 50 % with its own 60 %: change under 0.2, no trade. Without its own record, it would move to
  50 % and decide differently from its backtest (the 0.2 band crossed on one side shifted 5 decisions in 321 days on
  the live branch).
- **The record is the simplest way, not the more complex one:** it is the backtest's account object, created once per
  strategy and coin and left unchanged; no decision code is written. Without it, those three rules would have to be
  rewritten in the shared decision code, the decisions would differ from those the research tested, and the
  portfolio would have to be measured again before being trusted.
- **The realistic check comes for free:** the `mock` mode runs the real bot on recorded prices; run over the whole
  history, it is a backtest of the portfolio as it will trade (one account, coins netted, rounding, costs), compared
  with the research's numbers (B.9).

## The mechanism (agreed)
1. **A bar closes** on a coin and a bar size: each strategy on that coin and bar size decides on its own record,
   exactly as in its backtest. Its record may change (it bought, sold, closed) or not.
2. **At 00:00 UTC, once a day**, after the daily bars are decided: the account's **total** is read (`live`: from the
   exchange's API, Kraken Futures' `portfolioValue`: collateral plus open profit or loss and funding, in
   `live/kraken.py`, `account`; in `paper` and `live` it is read every hour, for the safety stop and the cap, and used
   for the scales at 00:00), and for each strategy on each coin:
   `scale = weight × (total ÷ N) ÷ its record's value`.
3. **Its real holding** = its scale × the coins its record holds. Between two trades of its record it does not move
   (it drifts with the price, as the record does).
4. **The coin's target** = the sum of the real holdings on that coin. It changes only when a record trades or at
   00:00 when the scales are set again: the research's rule (B.6, agreed), coming out of the arithmetic.
5. The target goes to execution (B.5): one order per coin for the difference with the account's position.
The records decide; the real account follows; nothing from the real account flows back into a decision.

**Example.** At 00:00 the account's total is 10,000 USD, N = 25 coins: BTC's slice is 400 USD; BTC at 55,000 USD.
| Strategy on BTC | Weight | Real money | Record's value | Scale | Record holds | Real holding |
|---|---|---|---|---|---|---|
| 077-01 | 0.333 | 133.3 USD | 1,250 USD | 0.1067 | bought 0.0136 BTC (60 %) | bought 0.00145 BTC (80 USD) |
| 074-01 | 0.2 | 80 USD | 900 USD | 0.0889 | sold short 0.0082 BTC (50 %) | sold short 0.00073 BTC (40 USD) |
| 001-01 | 0.1 | 40 USD | 1,100 USD | 0.0364 | nothing | nothing |
| **BTC's target** | | | | | | **bought 0.00073 BTC (40 USD)** |
If 074-01's record later closes its short, the target becomes 077-01's alone, 0.00145 BTC: buy 0.00073, rounded to
the exchange's step (0.0001 BTC): buy 0.0007 BTC.

**Why it is the research's arithmetic.** If BTC rises 2 % during the day: 077-01's record gains 1.2 %, its real money
+1.60 USD; 074-01's loses 1.0 %, its real money −0.80 USD; the account's 40 USD of BTC gains 0.80 USD = 1.60 − 0.80.
The real holding is the record's holding times a number fixed for the day, so the real profit on the coin is weight ×
the slice × the record's return that day: rule 6.

## Parked
- The account's total in `paper` (orders not sent): B.5.
- Fees paid by the real account against the records' modelled fees: B.8.
- The total's exact definition for margin and leverage: stage 3.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | One record per strategy and coin (the backtest's account, unchanged), on which the strategy decides; the real account holds, per coin, the sum of the records' holdings scaled to their real money, the scale set once a day at 00:00 from the account's total | the operator | "Yes, write B.4 considering our discussion" (after: "you propose to have individual record for each currency and strategy and apply this weighting between this simulated record and the real value of the portfolio") |
| 2026-12-03 | The operator's simpler alternative (no record; size from the total at every bar) not taken: it rewrites three decision rules in shared code and its decisions differ from the research's; the realistic check is the `mock` over the whole history instead | the operator | "I would prefer to have something clean"; the record reuses the code as it is |
