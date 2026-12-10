# Strategy traits: which measures are stable, and do they tell a strategy's effect on the portfolio? (2026-12-10)

## Purpose (the operator, 2026-12-10)
Three families of strategy characteristics, general (not one case): **loss potential**, **loss pattern** (frequent
losses made up by rare large gains), **resistance** (what it does when the market falls). Principle: a measure supports
a creation rule only if it is stable for a strategy from one period to the next (`BOX_PEERS_CALMAR_RUN.md`, "Next").
Step 1: stability (2016-2021 against 2022-2026, rank correlation across v8's 122 candidates). Step 2: the link, both
ways (a measure on one period against the strategy's effect on the live portfolio's Calmar on the other period).

## Files
`strategy_traits/traits.py` (the measures and effects; 4 processes, about 5 minutes), `traits.csv`,
`strategy_traits/analyse.py`, `analysis.csv`.

## Results
| Measure (each strategy alone, at the portfolio's multipliers) | Stability | 2016-21 measure → 2022-26 effect | 2022-26 measure → 2016-21 effect |
|---|---|---|---|
| R2 mean return on the portfolio's worst 10 % days | 0.97 | +0.42 | +0.19 |
| R1 mean return on the market's worst 10 % days | 0.96 | +0.44 | +0.15 |
| R3 downside capture | 0.96 | −0.44 | −0.11 |
| L1 expected shortfall (mean of its worst 5 % days) | 0.95 | +0.45 | +0.18 |
| L3 own worst fall | 0.77 | −0.42 | −0.17 |
| L2 worst 20-day loss | 0.68 | +0.40 | +0.25 |
| R4 downside / upside capture | 0.43 | −0.36 | 0.00 |
| P4 mean gain ÷ mean loss | 0.42 | +0.32 | +0.13 |
| P5 share of winning days | 0.42 | +0.07 | −0.10 |
| P1 share of days below its last peak | 0.37 | −0.12 | −0.20 |
| P2 longest stretch below its peak | 0.35 | −0.11 | +0.12 |
| P3 share of profit from its best 5 % days | 0.07 | +0.23 | +0.13 |
| **The effect itself** (a strategy's effect on the Calmar, 2016-21 against 2022-26) | **0.13** | | |

**Check (the risk factor's trap, 2026-12-02):** the stable measures are mostly how often the strategy is in the market:
rank correlation with its days in the market −0.90 (L1), −0.87 (R2), +0.76 (R3), +0.75 (L3), −0.75 (R1), −0.67 (L2).
Once the days in the market are known, their link to the 2022-26 effect falls to 0.06 to 0.18. Days in the market alone:
−0.45.

## Reading
1. **Loss potential and resistance are stable** (0.68 to 0.97): a strategy keeps them from one period to the next.
   But they are **mostly one trait: how much of the time the strategy is exposed to the market.**
2. **That trait tells harm in a falling period (2022-26: 0.40 to 0.45), not in a rising one (2016-21: 0.15 to 0.25).**
   Exposure hurts when the market falls and pays when it rises; and a strategy's effect on the Calmar is itself not
   stable between the halves (0.13).
3. **Loss pattern is weakly stable (0.35 to 0.42), and profit concentration not at all (0.07):** no rule can rest on them.
4. (Corrected below, "Correction": too broad.) So: no measure tells which strategy is good in every period. What is stable, and measurable at creation, is **how
   much market exposure each strategy brings**. That is a risk to spread and size, not a quality to select on.

## Step (a): how often and how much, and the share of the falls (the operator: "considering their temporality")
`strategy_traits/exposure.py`, `exposure.csv`, `analyse_exposure.py`. Each loss trait split into **how often** (days in
a position) and **how much when in** (per day in a position, per unit of position held). The target: the strategy's
share of the live portfolio's 3 deepest falls of the period, per unit of its weight (the bottom of the Calmar).
| Measure | Stability 16-21 vs 22-26 | 16-21 → share of 22-26 falls | 22-26 → share of 16-21 falls |
|---|---|---|---|
| how often: days in a position | **0.97** | **0.77** | **0.81** |
| how much: mean of its worst 5 % days held, per unit | 0.70 | −0.32 | −0.13 |
| how much: mean on the market's worst 10 % days, held, per unit | 0.82 | −0.38 | −0.15 |
| how much: downside capture when held | 0.82 | 0.31 | 0.08 |
| how often × how much | 0.94 | 0.73 | 0.72 |
| **the target itself (share of the falls per unit of weight)** | **0.84** | | |
How often and how much are nearly independent (rank correlation −0.28).

**Reading.** (1) Both are stable traits, the "how much when in" too (0.70 to 0.82) once time in the market is removed.
(2) **A strategy's share of the portfolio's falls is stable (0.84)**, unlike its effect on the Calmar (0.13): the
bottom of the Calmar is predictable, the top is not. (3) It is told mostly by **how often** the strategy is in a
position (0.77 and 0.81, both ways); how much when in adds little. (4) For (b): balancing the falls by giving money in
proportion to 1 ÷ time in the market is the parked risk factor (2026-12-02: the money went to strategies that rarely
trade and the return fell); a rule must cap a strategy's predicted share of the falls, not equalise it.

## Step (b): an exposure cap (designed and expected outcomes written before running, 2026-12-10)
**Rule.** A strategy's exposure share = its weight × its share of days in a position, over the sum of the same for
all held strategies (the stable predictor of its share of the falls, step a). No strategy may carry more than an equal
share (1 ÷ the number of strategies) × c; a strategy above has its weight lowered until it sits at the cap (repeated
until none is above); the others keep their weights (no money given to strategies that rarely trade: the parked risk
factor's trap); the size then follows the new worst fall, as the judge's frame does. Band: c = ⅔, 1, 3⁄2.
**Corrected before any result** (a design error): the shares add up to 1, so their mean is 1 ÷ n and a cap at or
below it cannot hold for all at once (the weights collapsed to 0). The cap is above the mean: **no strategy carries
more than twice an equal share** (c = 2), band 4⁄3, 2, 3. On 2016-2021 three are above 2 ÷ 15: 032-01 (about 25 %),
001-01 (about 18 %), 018-05 (about 17 %).
**Test.** The live 15 at today's weights as the base. Days in a position read on 2016-2021, judged on 2016-2021, from
2022, all years; and the other way (read on 2022-2026, judged on 2016-2021). `strategy_traits/cap.py`.
**Expected:** A: falls smaller (worst fall, Calmar better) both ways, the return at the accepted fall equal or higher;
B: falls smaller, return lower by more: Calmar no better; C: little changes (few above the cap).

### Step (b): results (`strategy_traits/cap.py`, `cap.json`)
| Cap 2 (no strategy above twice an equal share of the exposure), chosen on 2016-21 | today | capped |
|---|---|---|
| weights changed | | 032-01 0.10 → 0.035; 001-01 0.10 → 0.048; 018-05 0.10 → 0.053 |
| 2016-21: worst fall / Calmar / Sharpe | 12.5 % / 5.19 / 2.71 | 10.2 % / 4.06 / 2.65 |
| from 2022: worst fall / Calmar / Sharpe | 17.2 % / 1.52 / 1.47 | 12.0 % / 1.79 / 1.68 |
| all years: worst fall / Calmar / Sharpe | 17.2 % / 2.71 / 2.20 | 12.0 % / 2.68 / 2.25 |
| size (judge's frame) | 0.935 | 0.939 |
| all years: return at the accepted fall | 46.7 % | 32.4 % |
The band (4⁄3, 2, 3) and the other direction (chosen on 2022-26) go the same way: the tighter the cap, the smaller
the falls in both periods, the higher the Calmar from 2022 and the lower in 2016-21.

**Reading.** Outcome **B, as an insurance**: the cap cuts the worst fall in both periods (from 2022: 17.2 % → 12.0 %)
and raises the Calmar and the Sharpe in the falling years, but costs gain in the rising years (2016-21 Calmar 5.19 →
4.06); over all years the Calmar is unchanged (2.68 against 2.71) with a worst fall 30 % smaller. **The return at the
accepted fall falls (46.7 → 32.4 %) because the size does not follow the smaller fall**: the size reads the worst fall
at the factors (19 coins, before the size), which barely moves (0.935 → 0.939) while the portfolio's own worst fall
drops by 30 %. That is the sizing measure's weakness already seen with E1 (it moved the other way there): to settle
before the judge's figure can decide.

### Step (b) again, each portfolio sized as a real version (the operator: "isn't it because the weight has been capped while others were not readjusted?")
**Why the first figures were wrong.** The sizing's worst fall is measured after the coin factors, which bring each
coin to one reference swing from the portfolio's own weighted returns (`combine/helper/sizing.py`, `factors`): it does
not depend on the weights' level. The judge's frame keeps the live file's coin factors (`change.md`, "the frame"), so a
change that lowers weights puts less money to work while the size does not move. A real version measures the coin
factors again when the weights change (`sizing.md`). `strategy_traits/cap_refactored.py`, `cap_refactored.csv`: each
portfolio with its own coin factors, correlation factor and size (today re-measured gives the live figures exactly).
| | today | cap 4⁄3 | **cap 2** | cap 3 |
|---|---|---|---|---|
| 2016-21: yearly return / worst fall / Calmar | 64.9 % / 12.5 % / 5.19 | 59.9 % / 18.7 % / 3.20 | 63.7 % / 14.2 % / 4.48 | 63.4 % / 12.7 % / 5.01 |
| from 2022: yearly return / worst fall / Calmar | 26.2 % / 17.2 % / 1.52 | 34.0 % / 15.9 % / 2.14 | 31.2 % / 16.8 % / 1.86 | 26.7 % / 17.1 % / 1.56 |
| all years: yearly return / worst fall / Calmar | 46.7 % / 17.2 % / 2.71 | 48.0 % / 18.7 % / 2.57 | 48.6 % / 16.8 % / 2.89 | 46.2 % / 17.1 % / 2.70 |
| all years: Sharpe | 2.20 | 2.22 | 2.25 | 2.21 |
(chosen on 2016-21; chosen on 2022-26 gives the same picture.)

**Reading.** Sized as a real version, the cap at 2 raises the return from 2022 (26.2 → 31.2 %) and over all years
(46.7 → 48.6 %), with a higher Calmar from 2022 and over all years, and a lower one on 2016-21 (the worst fall there
moves from a 7-day crash to a deeper one). **The band is not even:** 4⁄3 lowers the all-years Calmar (2.57), 3 changes
almost nothing; by the judge's rule (every setting) it does not pass. **The frame** (the judge keeps the live file's
coin factors) misled twice today (E1 up, the cap down): it should measure the factors again for each changed portfolio,
as a version does (a change to `change.md`, the operator's).


## Correction (2026-12-10, the operator: "think about your conclusions twice before telling them as facts")
The statement above that "a per-strategy gain read on past years does not rank what a strategy will bring later" was
too broad. What was measured is narrower: among strategies **already selected**, inside one box, their rank **against
each other** on gain per day held does not repeat (0.02 to 0.04). Measured since (`strategy_traits/gain_persistence.py`):
of v8's 122 candidates, all earned in 2016-2021 and **113 of 122 still earn in 2022-2026**; the rank of their mean
return repeats (rank correlation **0.80**), their Sharpe too (0.45); the 15 held earn in both periods (15 of 15),
keeping about 28 % of their 2016-2021 gain (median). **The research's selection carries to years it did not see; what
does not carry is the fine ranking among strategies that all passed it.** E1 to E3 failed for that narrower reason.
