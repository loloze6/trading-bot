# n1217_volume_run (session 5 of the night of 2026-12-17): stopped at step 2, no idea tested

The need: make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst
fall, on years not used to choose. This run's part: widen the pool with ideas whose main information is volume.

Command (as written in the session's task):
`run_brief.py --run n1217_volume_run --python /home/user/venv/bin/python --theme "$(cat runs/night_20261217/themes/volume.theme.txt)" --data-use 2 --budget 35`
Research coins (data use 2): XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM.

## The brief step 1 wrote (`01_brief/briefs/133_trade-size-separates-informed-from-crowd.md`, bar 1d or 1h)
> A coin's volume is made of trades, and the size of the average trade says who is trading. Read a period's volume
> against its number of trades. When volume swells mostly because the count of trades jumps while each trade stays
> small, the flow is a crowd: many small, attention-driven orders arriving together, often from late retail buyers or
> sellers reacting to the move itself. Liquidity providers absorb that crowd and are paid for it, so the move it made is
> partly given back over the following periods. When volume swells mostly because the average trade grows larger, with
> no comparable jump in the count, the flow is a few large participants. They are usually better informed or carry a
> mandate, and they slice one big order over many periods because the book cannot take it at once. Their move continues
> while the order is still being worked. The price only gives the direction: the way the move went is the way that
> continues after large-trade volume, and the way that reverses after small-trade volume. This reason is mine, drawn
> from how order flow is usually split between informed and crowd traders. I do not know that it holds in crypto spot
> books, where bots split orders into many small trades and can hide large flow inside a high trade count. The theory is
> wrong if moves on large-average-trade volume continue no more than moves on small-trade crowd volume. It is also wrong
> if trade size adds nothing beyond the level of volume, or if the order of the two is reversed.

## Counts
| What | Count |
|---|---|
| Briefs written | 1 (133); the resumed call reused it, no second brief |
| Ideas written by step 2 | 0 (two calls, both "no ideas") |
| Ideas tested (own brief / follow-ups / taken from other runs) | 0 / 0 / 0 |
| Step 5 verdicts | none |
| Step 6 verdicts | none |
| Real and paying | none |
| Components built by the components step | none (the loop never started) |

## USD and time, by step
| Step | Calls | USD | Seconds |
|---|---|---|---|
| Step 1 (brief) | 1 | 0.6087 | 14.9 |
| Step 2 (ideas) | 2 | 0.1301 | 10.7 |
| Loop (steps 3 to 7) | 0 | 0 | 0 |
| **Total** | 3 | **0.7388** of 35 | about 26 s of model time; calls at 00:08 and 00:12 UTC |

## Failures
Step 2 refused the brief twice, with the same reason:
- 00:08 UTC: "Every consequence needs the number of trades in a period, to split volume into trade count and average
  trade size, and the bars hold only open, high, low, close and volume."
- 00:12 UTC (resumed call, same brief): "every consequence of this brief depends on the number of trades in a period
  ... The bars carry only open, high, low, close and volume."

**Cause (measured in the files, nothing changed):** the steps' prompts and the shared definition disagree about the data.
- `common/data_available.md` lists `number_of_trades` as provided (class "volume"), measured with values in the 85
  Kraken files; `trading-bot/tools/ingest_kraken_archive.py` fills it with Kraken's real per-bar count.
- Step 1's prompt (`01_brief/helper/system_prompt.md`, line 3) and step 2's (`02_ideation/helper/system_prompt.md`, line 6) both say
  the bars are "open, high, low, close, volume".
- The theme names the number of trades; step 1 built the brief on it; step 2, told the column does not exist, refused.
  The theme cannot be met as written while step 2's picture of the bars leaves out the trade count.
- Not checked: whether step 3's plan and the engine hand `number_of_trades` to a strategy (needed for any fix to work
  end to end).

## Reading (five lines)
1. This kind of idea gave nothing yet, not because volume ideas fail but because the run never reached a test: 0.74 USD, 0 ideas.
2. The fault is the workflow's own description of the data: one sentence in steps 1 and 2 that predates `data_available.md`'s trade-count line.
3. The general fix (operator's go needed): steps 1 and 2 read their picture of the bars from `common/data_available.md` instead of a fixed sentence, after checking step 3 and the engine pass `number_of_trades` to a strategy.
4. With that fixed, rerun the same theme on the same run (it resumes with brief 133, step 2 is called again): the trade-size split is a flow idea the research has never tested.
5. A practitioner would first measure, free, whether average trade size (volume / number_of_trades) carries information beyond volume on the 12 research coins, since bot order-splitting may wash it out (the brief's own doubt).
