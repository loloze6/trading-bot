# The paper test of the learning model, on days nobody has read (prepared 2026-12-24, nothing built)

**Decision asked of the operator:** whether to start it. No order is sent, no money is used.

## What it can tell, and when
A true Sharpe of 1 against none, one-sided, error 5 in 100:
| To pass it, if the true Sharpe is | 1 time in 2 | 8 times in 10 |
|---|---|---|
| 1 (what 2022 to 2026 gave) | 141 weeks (2.7 years) | 323 weeks (6.2 years) |
| 2 | 35 weeks | 81 weeks |
| 3 (what the years to 2021 gave on Kraken) | 16 weeks | 36 weeks |

So **a few months cannot say whether a Sharpe of 1 is real.** They can say three other things, sooner:
| Question | How soon |
|---|---|
| Does the machine say live what it says in the replay? | from the first week, exactly |
| What does a trade cost on Kraken Futures in the first minute? | some weeks: every change of position is one measure |
| Is it as good as to 2021 (Sharpe 3)? | about 4 to 8 months |

## Order of work
The cost first (direction 10 records it now). Above 15 bps a side this test is not started: at that cost the reading gave 0.16.

## From when
From the first full hour after the model file, the code and this page are committed and unchanged. The days between 2026-09-01 and that hour stay unread; using them would need the operator's decision, once.

## What is written down each hour, before anything is known of the next
| Line | Content |
|---|---|
| When | the hour's close; the time each candle was received; the time the saying was ready |
| Inputs | a fingerprint of the 760 hours read; coins missing or late |
| Said | for each coin: usual move, size, way, expected gain; the model's version |
| Positions | before and after, for both rules below |
| Prices | Kraken Futures' best buy and sell price and the mark: at the close, when the saying is ready, and 1, 5, 15 minutes later; money offered at the best price |
| Funding | the rate of the hour |
Lines are only added, never rewritten; each day's file is committed. A missed hour is written as missed and is not filled in afterwards.

## What is judged
- **Two rules, both written each hour:** the candidate as read; and `keep` (stay in until the expected gain the other way passes 19 bps), which traded 39 % less to 2021 and has never been read after. Two tries, so error 2.5 in 100 each: at Sharpe 1, 8 times in 10 takes 7.8 years.
- **Models:** a new one every 3 months, taught by the same script on all hours before. Any other change starts the count again.
- **Cost charged:** the price really shown when the saying is ready (buy at the seller's price, sell at the buyer's), plus Kraken's fee of 5 bps a side, plus funding. Beside it, 9.5, 12 and 15 bps on the mark.
- **Each night:** the replay of the day from the stored candles must give the same sayings and positions.

## Read when
- Every week: hours missed, replay equal or not, cost of a change. **Not the gain.**
- The gain, at 26 and 52 weeks, then every year: shown with its error. At 52 weeks a Sharpe carries an error of about 1.
- **Stop early** if the cost is above 15 bps on 300 changes or more, or if the replay cannot be made equal.
- **It does not go to live money on this test alone** before the times in the first table; a small amount sooner is the operator's choice to risk, not a proof.

## Open
Whether the host can read Binance's hours; the second in which its closed candle arrives; XMR, which has no Binance signal; what to do when Binance is down (today's rule: out, at a cost).
