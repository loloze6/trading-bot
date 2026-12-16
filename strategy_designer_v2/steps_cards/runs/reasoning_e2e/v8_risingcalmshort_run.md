# Research run on the reasoning layer's direction: rising calm, short (campaign v8, night of 2026-12-16)

Purpose, plan and expected outcomes: `../REASONING_E2E_NIGHT_RUN.md` (written before the launch).
The direction: `reasoning/theme/v8_run/rising-calm-short.theme.txt`, box "rising calm, short"; the chain that wrote
it: `reasoning/why|need|how|box/v8_run/`.

## Results
(Run by its own session, 2026-12-16 00:35 to 07:05 UTC, about 01:35 to 08:05 Paris.)

**In one line: 30 ideas run, 26 backtested; none both real (step 5 confirmed) and paying (step 6). So no find went to
the judge.** Stopped on the budget: 40.05 of 40.00 USD.

### The brief step 1 wrote from the theme (`01_brief/briefs/133_rising-calm-down-volume-distribution.md`)
Header: instruments XRP, ATOM, ZEC, LDO, GRT, DOGE, XMR, FIL, ADA, BTC, TRX, NEAR; regime rising calm; side short only.

> In a rising, calm market, a coin's coming falls show first in where its volume trades. Heavier volume shifts onto its down days while the price still drifts up. The coin then falls over the next day or days. When the volume shifts back onto up days, the risk of a fall passes.
>
> The reason is who is trading. After weeks above its long mean on small swings, many holders sit on gains. Some are large or patient, and they start to take profit. A calm uptrend gives them a steady, patient bid to sell into. So they sell in pieces on the days the price dips, and those days trade heavier. Price barely yields at first because buyers absorb the supply. Once that absorbing bid has met enough supply, the next dips are not refilled, and the coin falls.
>
> The sign of a fall here is the split of volume between down days and up days. It is not:
> - the size of the move in usual swings,
> - where the close sits in the day's range,
> - the run of down days,
> - the level of volume against its average.
>
> In a calm rise those other measures look ordinary. The shift in who trades on which days is what changes.
>
> This is a mechanism I propose, not one taken from a source. Profit-takers may instead sell into strength, on up days. If so, their trace would show the other way, and the effect would be weak or reversed.
>
> The theory is wrong if, in rising calm markets, a larger share of recent volume on down days does not come before more next-day falls than rises. It is also wrong if it comes before rises.

The brief was written once. The run was restarted three times (each background task stops after 2 hours: 02:36, 04:37 and
06:37 UTC). Each restart said "step 1: resumed with 133_... (the brief already written for this theme)" and made no
new brief from the theme. Two more step 1 calls came from the loop's discoveries, not from the theme: brief 134
(`134_rising-calm-wide-swing-coins-fall`, from discovery `101-02.g1.b1.g2`) and, at 06:50, a discovery whose theory
was already brief 100 ("already indexed", so no brief was written).

### Ideas tested (30 rows in `orchestration/run_idea/v8_risingcalmshort_run/table.md`)
| Where the idea came from | Ideas |
|---|---|
| The run's own brief 133 and its follow-ups (7.b/7.c) | 9 (133-01, -02, -03, -04, 133-02.b1, 133-04.b1, -04.b2, -04.b1.b1, -04.b2.b1) |
| Brief 134, written in this run from a discovery | 3 (134-01, -02, -03) |
| Taken from other runs in the box (`taken_from`) | 10 (night20261210_c2a: 5; night20261203_r03: 3; night20261210_c3: 2) |
| Follow-ups made in this run of the taken ideas | 8 (129-01.b1, 129-01.b1.b1, 101-02.g1.b1, 101-02.g1.b1.g1, 122-01.c1.b1, -c1.b1.b1, -c1.b1.b2, -c1.b1.b1.b1) |
| **Total** | **30**: 20 from this run's own briefs and follow-ups, 10 taken from other runs |

At startup the box held 71 ideas taken from other runs.

| Step | Count |
|---|---|
| Step 3 | 26 plans; 3 untestable (126-02.e3.e1.e1, 134-01, 134-02); 1 missing components (122-01.c1.b1.b2). Three earlier "missing components" (133-03, 129-02, 130-02) were run after `components` filled the gap |
| Step 5 (of 26) | confirmed 1, inconclusive 13, no effect 12 |
| Step 6 (of 26) | not profitable enough 26. All 26 failed the same five checks: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar |
| Real and paying | **0** |
| The one confirmed | `101-02.g1.b1_deep-slip-more-coins`: confirmed (-2.06), not profitable enough |

### The judge's rows
None. No find was both confirmed and profitable enough, so nothing was put through the judge's `add` on v8. The register
was not rebuilt (nothing needed it).

### USD and time
| Step | USD | Time (summed) |
|---|---|---|
| Step 1 (3 calls: theme, discovery 134, discovery already indexed) | 1.86 | 0.8 min |
| Step 2 (2 calls) | 0.28 | 0.4 min |
| Step 3 | 8.34 | 15.3 min |
| Step 4 (backtest) | 0 | 257.9 min |
| Step 5 | 5.23 | 16.7 min |
| Step 6 | 0 | 0.9 min |
| Step 7 lines | 19.54 | 46.6 min |
| `components` (3 calls, 4 wishes answered) | 3.57 | n/a |
| Not in the tables above (the loop's total minus these) | 1.23 | n/a |
| **Total (the loop's count)** | **40.05** | 6 h 30 wall clock (00:35 to 07:05 UTC) |

`components` built 4 components on this branch under the standing go (2026-11-17), with records in
`components/builds/<name>/answer.md`:
- 2 new: DepthBelowHighTimesVolatilityComponent and ThinVolumeUpDayCountComponent.
- 2 changed: DownDayVolumeShareComponent gains a `prior_period` option, and BelowAverageAgitatedAgeComponent is rebuilt
  after a build that was cut short at the 04:37 restart and undone.

Their code is in `trading-bot/strategies/strategy_components.py` and `trading-bot/tests/built_components/`
(commit 67ca91eb2fa). Merging into master stays the operator's go. Its index and journal were updated too, along with
`component_catalogue.md` and `idea_category_components.csv`. The run also added rows to the similarities register
(`books.json`, `INDEX.md`, `COMPARISONS.md`).

### Failures
No step crashed. Three restarts were caused by the 2-hour background limit. The idea cut off at 06:37
(`122-01.c1.b1.b1_repeated-floor-break-slides`) resumed and finished ("its run was stopped before it finished"). No
second brief came from the theme.

### Reading against the expected outcomes
Outcome 3 ("the short side most likely finds nothing real and paying") happened: 0 of 26 backtested. No major improvement
(outcome 4) came from this direction. Step 5 called the brief's own theory (the volume shifting onto down days) "no effect" or
"inconclusive" in all 9 of its ideas. That idea is the theme's own test of the chain ("proven wrong if no information
read before the close tells the falls from the rises"): on these coins and windows, it was not shown.

