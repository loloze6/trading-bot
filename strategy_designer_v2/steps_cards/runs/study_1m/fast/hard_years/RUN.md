# Does anything earn in the hard years beyond luck? (asked by the study session, 25 December 2026, 16:22 Paris)

# Written before any count is read
**Known before** (`lasting/RUN.md`): in 2022, 2025, 2026 the best third by past Sharpe loses, all books together lose 2.1 bps a day (0.7). I have seen group averages by year, no count of books that earn in both.

**Books.** Every book ever judged: the 86 drawn at random, each for 20, the 250 recorded, each for itself (`lasting/`); the drawn alone beside. 25 coins, spot, our costs, no funding. *Hard years:* 2022, and 2025-01 to 2026-08-31: two stretches, a book must earn in BOTH. *Good years:* 2020-21, and 2023-24, the same way.
**No skill** (checker C's draw, `checkerc/later_noskill.py`, applied inside each stretch). A book's day = its share of the market (b on the average coin, read on the stretch itself) x the market, less its costs, plus a rest. The rest's average is put to 0; its months are drawn again inside the stretch, the same months for all books, so books alike stay alike. The market and the costs stay as they were. 5,000 draws. The rest is taken before costs.
**Counted**, real against the draws:
1. *Books that earn in both:* net Sharpe above 0 in each stretch, in 100 of all books by the weights. **THE MARK: more than 39 draws of 40.** Then before costs (second look: same mark).
2. *The tail:* a book's worse of its two Sharpes. The 90th and 97.5th of 100 by the weights, and the best one, against the same in each draw. Beyond chance at 39 of 40.
3. The good years, the same: to show that the method sees something where there is something.
4. *What it could see:* one book in N given a true Sharpe of 1 on top (rest's average raised in both stretches), the largest N found 4 times in 5.
**If more than chance:** what they have in common by the five questions of `common/idea_category.md`, side, bar: a lead only. **In any case, the holes:** every plan ever judged by step 5, once a criterion (`draw.py`'s list), classed by `common/idea_category.py` from its config: tries by information, reason to earn, compared with what, horizon, method, side. Its lists were fixed by the operator on 30 November, whether tried or not.
**Expected.** Net, hard years: 15 to 20 of 100, chance 12 to 20: not more than chance. Before costs: 30 against 25: not shown. Tail: not beyond chance. Good years: 60 against 45 net, beyond chance. Seen 4 times in 5: one skilful book in 10. Holes: derivatives, on-chain, news, other markets, relative value, carry and event nearly empty; price and trend or reversal over 80 of 100.
**Limits known before.** The ideas were written by people and models who knew these years, and the recorded were kept on all of them: that can only raise the real count. So "more than chance" would prove little, "not more" says much. b read on the stretch itself takes out a little of a true gain that moves with the market.
**Variants:** 2 stretches of years x net and gross; 3 points of the tail.
**Why this can't leak:** it describes finished years, chooses nothing; nothing after 2026-08-31.

# What came (25 December, 16:26 Paris; `count.py`, `kinds.py`, `after.py`, `tables/`)
**A little more than chance, and nothing to hold on to. 24 books of 100 earn after costs in both hard stretches where chance gives 13; but the best are no better than the best of chance, the same books do not lead in both, and no trait finds them. The ideas judged are nearly all one kind: price alone, trend or reversal, held for days.**

## 1 and 2. The count (every book; no-skill draws beside)
| Hard years (2022, and 2025 to August 2026) | Real | Chance | 1 draw in 40 above | Draws at or above |
|---|---|---|---|---|
| **Earn in both, of 100, after costs** | **24.0** | 13.2 | 23.2 | **1.9 of 100** |
| the same, before costs | 31.2 | 21.3 | 32.5 | 4.0 |
| 2022 alone, after costs | 41 | 29 | 43 | 4.9 |
| 2025-26 alone, after costs | 46 | 29 | 45 | 2.0 |
| **Worse of the two Sharpes: 90th of 100** | 0.28 | 0.10 | 0.41 | 11 |
| 97.5th of 100 | 0.57 | 0.45 | 0.90 | 27 |
| **The best** | **0.85** | 0.81 | 1.49 | 44 |

| Good years (2020-21, and 2023-24) | Real | Chance | 1 draw in 40 above | Draws at or above |
|---|---|---|---|---|
| Earn in both, of 100, after costs | 63.4 | 42.2 | 51.9 | 0.0 |
| 90th of 100; the best | 1.79; 2.36 | 0.99; 1.60 | 1.44; 2.19 | 0.0; 1.1 |

- **The mark is met by a hair after costs** (24.0 against 23.2), missed before costs (31.2 against 32.5). The drawn alone: 25.6 against 24.4, and 32.6 against 33.7: the same.
- **The tail is not beyond chance at any point.** The method does see a tail where there is one: in the good years all of it is beyond.
- What it could see: one book in 3 with a true Sharpe of 1 added is found 8 times in 10, one in 5 only 4 in 10. So a few good books among many could hide from the count; the tail is where they would show, and they do not.

**Trying to break it** (`after.py`, after the count): the draw made wider, months drawn by two or four together: 1.2 to 2.1 draws of 100 at or above. The count stands.
**But it is not a skill that lasts from one hard stretch to the other:** the ranks of 2022 and of 2025-26, market out, have a link of **+0.02 (0.18)**; drawn alone +0.01, recorded alone +0.03. More books than chance are a little above 0 in each; not the same ones ahead.
**And the writers knew these years.** Written before: "more than chance" would prove little. It is what a hand that knew 2022 would leave.

## 3. What the earners share: nothing that finds them
22 of the 86 drawn (18 families), 32 of the 250 recorded. They make +1.9 bps a day in the hard years (chosen on them, so flattered), and **+0.5 in the good years, where the others make +4.3.**
| Trait: earners of 100 with it, without | Drawn | Recorded |
|---|---|---|
| Short | 36, 19 | 15, 13 |
| Daily bars | 31, 5 | 12, 15 |
| Reads volume | 7, 30 | 3, 14 |
| Opposes the past 10 days | 16, 28 | 6, 14 |
| Past Sharpe above 1 at the end of 2021 | 17, 29 | 10, 20 |

14 traits asked. **None that raises the count among the drawn does so among the recorded; three lower it in both:** reading volume, buying what fell (or selling what rose), and a high past Sharpe. Leads with few books (1 of 15, 3 of 19, 4 of 23), no errors given: to say what not to expect, not a rule.
**The books we kept earn in both hard stretches half as often as the drawn: 13 of 100 against 26.** We kept on all years, and what we kept is long.

## 4. What was never tried (2,160 plans judged, 1,981 books; `common/idea_category.py`, its lists fixed on 30 November)
| Information read | Plans | | Reason to earn | Plans |
|---|---|---|---|---|
| Price | **2,116** | | Trend | **1,048** |
| Volume | 305 | | Reversal | **837** |
| Calendar | 168 | | Seasonality | 168 |
| Trades and order book | 12 | | Flow and liquidity | 7 |
| Other markets, other coins | 3 | | Relative value between assets | 3 |
| **Derivatives (funding, open contracts, options)** | **0** | | **Carry** | **0** |
| **On-chain** | **0** | | **Value** | **0** |
| **Sentiment and news** | **0** | | **Volatility itself** | **0** |
| | | | **Event** | **0** |

A plan can count in several lines; 305 name no reason. Horizon: within a day 144, days 1,520, weeks 478, months 18. Method: one rule 861, several rules 1,271, a fitted model 28, **a learned one 0**. Compared with other coins at the same moment: **3 of 2,160**. Bars: daily 1,807, hourly 244, 4-hour 109. The three largest cells (price, trend or reversal, days or weeks) hold 1,346 plans.

**Of these holes, this study has already looked into some, outside the workflow** (`STUDY_1M_RUN.md`):
| Hole | Looked at here | State |
|---|---|---|
| Funding, open contracts, who holds what | `positions`, `premium`, `crowd` | no candidate kept |
| Options (selling the expected swing) | `insurance`, 4 tries | no candidate at real prices |
| News, attention | `crowd` | nothing |
| Events (listings, delistings) | `events`, 32 tries | nothing that can be had |
| Coin against coin | `cross_section`, `patterns` | died after 2021 |
| Learned model | `learning`, 23 tries | the cost eats it |
| Other markets (gold, indexes) | 8 markets | not enough |
| On-chain: dollars held as stablecoins, dollars moved on chains (the whole market) | `outside`, facts A28, O9, O10 | nothing: the money follows the price |
| **On-chain, coin by coin: how much a coin's own chain is used** (addresses, transactions) | no line found | **not tried, as far as the files say** |
| **Value: the price against what holders paid** | no line found | **not tried, as far as the files say** |
| **Months as a horizon** | 18 plans | hardly tried |

The state column is read from the register's lines (`STUDY_1M_RUN.md`, `FACTS.md`), not looked at again. (My first text, 0586959f1ee, said on-chain was never tried by anyone: wrong, `outside/` had read the market-wide part.)

## What it says, together
- Choosing better among these ideas cannot repair the hard years: there is no group of books that stand out in them to be chosen.
- The hard years were asked 2,160 times nearly the same question. That it fails there says something about price, trend and reversal over days, **not about what else could earn.**
- Most holes were tried by this study outside the workflow, and gave nothing. **Two are left as far as the files say:** the use of a coin's own chain, and its price against what holders paid.

**Against what I expected.** Wrong: the count is above chance (24 against 13; I wrote "not more"). Right: before costs not shown; tail not beyond chance; good years beyond. Right on the holes, but emptier than I wrote: eight lines at 0, or 3.
**Limits:** no funding; five live coins absent; b read inside each stretch; the drawn carry the weight, so 22 books make the 24; the sides of 1,426 plans are not written, so the table has no side.
**Variants read:** as written (2 stretches of years, net and gross, 3 points of the tail), then 4 wider draws, 1 link, 14 traits.

## Facts for the register
| Fact | Size and error | Years, books | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **A few more books than chance earn in both hard stretches, none stands out** | 24 of 100 against 13 (1.9 draws of 100); the best 0.85 against 0.81 by chance | 2022, 2025-26; 336 books for 1,955 | the writers knew these years | before costs not shown | no choice among these ideas repairs the hard years | `hard_years/` |
| **What a book does in 2022 beyond the market says nothing of 2025-26** | link +0.02 (0.18) | the same | - | links under about 0.35 not seen | do not pick by 2022 | `hard_years/tables/after.json` |
| **In the good years many stand out** | 63 of 100 against 42; the best 2.36 against 1.60 | 2020-21, 2023-24 | trend in a rising market | hard years | the method sees what is there | `hard_years/tables/count.json` |
| **2,116 of 2,160 plans read the price; none reads derivatives, the chain or news** | trend or reversal: 1,885 mentions | every plan judged | how briefs are drawn | the study tried some outside | where to look next | `hard_years/tables/kinds.json` |

## Next question
**Does the use of a coin's own chain, or its price against what holders paid, say anything of the next weeks, in 2022 and 2025-26 first?** `common/data_map.md` has the sources already: Coin Metrics, free, no key, active addresses for 16 coins (from 2009 to 2020-12), price against holders' cost for 15; daily, known 1 to 2 days late. **What weakens it before it starts:** the site rebuilds its history, so what was on the page on a given day is not on file; both series contain the price or follow it (money did, `outside/`); weeks as a horizon give few bets; and 8 of the 24 live coins have nothing. An observation, coin against coin and with the market out, one form each, would take under an hour of machine. I would not expect it to repair the hard years; it would close the last two holes.
