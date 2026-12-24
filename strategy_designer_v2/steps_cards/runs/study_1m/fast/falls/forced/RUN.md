# Dig 12: does the market come back after a shared fall because sales were FORCED?

**Asked:** the market comes back after a fall shared by two thirds of the coins; the only reason given so far is a guess, forced sales. Can they be seen, and does the return grow with them?
**Answer: they are seen, and the return does not grow with them. The guess is not shown: the fact stays without a reason.** Observation, no rule. Rules, predictions and mark were committed before any link (`forced.py`).

## What free data exists
| Record | From | Used |
|---|---|---|
| Bitfinex, every forced closure, with its side | 2019-07-28 | F1 |
| Kraken Futures, forced and traded by the hour, no side | 2020-02-26 (5 contracts), 2022-03 (today's) | F2 |
| Binance's perpetual under its usual level, by the minute | 2020-01 | F3, a trace |
| Bursts of sales in BTC's and ETH's spot minutes | 2017-12 | F4, a trace |
| Binance's own list (2023-06 to 2024-10 only), Deribit (from about 2024-11), BitMEX and dYdX v3 (refused or down) | | no |

158 of the 195 falls can be read (49 to 2021, 109 since).

## Forced sales are really there
Of 100 dollars traded, closed by force (the middle case):

| | An ordinary day | The 24 h of a shared fall | The heaviest tenth of falls |
|---|---|---|---|
| Bitfinex | 0.02 | 0.61 | 6.02 and more |
| Kraken Futures | 0.65 | 1.63 | 4.27 and more |

The larger the fall, the more is forced (link 0.52). (Bitfinex counts longs only.)

## But they do not say how much comes back
| The guess predicted | Seen (main gauge: Bitfinex and Kraken together) | |
|---|---|---|
| 1 MORE forced, more comes back, same size and agitation | link -0.06 (error about 0.08); to 2021 0.00, since -0.07; above 0 in 3 years of 7 | no |
| 2 SOONER, in the first 4 hours | -0.04 | no |
| 3 more once the forced sales are OVER | right side, -0.10, luck 15 in 100 | not shown |
| falls with little forced come back little | the third with least forced: +1.25 % (0.71), 37 of 53 up | no |

| Third | Fall, 24 h | Next 24 h (error) | Up | To 2021 | 2022 on |
|---|---|---|---|---|---|
| least forced | -4.3 % | +1.25 % (0.71) | 37 of 53 | +1.26 (2.04) | +1.34 (0.54) |
| middle | -7.4 % | +1.88 % (0.67) | 33 of 52 | +3.38 (0.98) | +1.22 (0.85) |
| most forced | -9.5 % | +2.00 % (0.99) | 39 of 53 | +3.88 (2.10) | +1.01 (1.04) |

Means before costs. The rise from third to third goes with the size of the fall, is inside the errors, and is absent since 2022.
The two traces do not help the guess: at the same size and agitation F3 gives -0.03 and F4 -0.13. The strongest links of the 15 go AGAINST it (F3 on the first 4 hours -0.17, F2 since 2022 -0.20): written down, not claimed, they were not predicted.

## The other explanations
| Idea | Seen |
|---|---|
| (a) size alone: a larger fall comes back more | link 0.10, luck 21 in 100; not shown either |
| (b) buyers waiting for the daily close: the return gathers after 00:00 UTC | no: 6.1 bps an hour (2.8) BEFORE 00:00, 2.4 (6.3) in the 3 hours after, 8.2 (2.8) later; an ordinary hour 0.8 |
| (c) luck of few cases | what the table looks like: signs change with the years and the gauges. It speaks of what tells falls apart, not of the average return itself |

## Limits
- "Not shown" is not "false". The two gauges are two small places and agree only in part (link 0.35 over the falls), so a true link would look weaker here than it is. Roughly, a true link above about 0.15 would be hard to reconcile with this; a small one could hide.
- Forced sales are present in nearly every shared fall. That they matter as "there or not there" cannot be tested on this list: it holds almost no fall without them (2 with none on Bitfinex).
- The heaviest places of 2018-21 (BitMEX, Binance) are not read; nothing before 2019-08.
- `crowd/forced.py` found the same by the hour, 2022-24: forced closures add nothing to the size of the move.

## What follows
- The brief's second half (where else do forced sales happen?) was tied to the guess holding: not done.
- Do not size or choose shared falls by how much was forced.

## Faults found on the way
Bitfinex's list sometimes answers "nothing" while records exist. Three months were cut short (2020-02, 2021-10, 2024-03), with four falls inside. Found before any link was computed; fetched again; the end and the middle of all 85 full months then compared with the list read backwards: no record missing.
