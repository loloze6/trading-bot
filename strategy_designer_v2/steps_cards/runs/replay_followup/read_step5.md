74 verdicts; 74 model calls; 14.5060 USD
Statuses: {'inconclusive': 35, 'confirmed': 25, 'no effect': 14}

| Ideas naming | Paying (pinned) | confirmed | inconclusive | no effect | not observable | mismatch |
|---|---|---|---|---|---|---|
| all | 74 | 25 | 35 | 14 | 0 | 0 |
| calm | 7 | 1 | 6 | 0 | 0 | 0 |
| choppy | 2 | 0 | 2 | 0 | 0 | 0 |
| choppy agitated | 5 | 3 | 2 | 0 | 0 | 0 |
| choppy calm | 23 | 1 | 10 | 12 | 0 | 0 |
| falling | 4 | 2 | 1 | 1 | 0 | 0 |
| falling agitated | 10 | 2 | 8 | 0 | 0 | 0 |
| falling calm | 7 | 5 | 2 | 0 | 0 | 0 |
| rising | 9 | 6 | 2 | 1 | 0 | 0 |
| rising agitated | 1 | 0 | 1 | 0 | 0 | 0 |
| rising calm | 6 | 5 | 1 | 0 | 0 | 0 |

Regime check by code (result.json regime_check, passed): {True: 74}
  share of active bars in the plan's regime: min 1.000, max 1.000

Stored step 5 (old rule, the night's own run) -> fresh: {('inconclusive', 'inconclusive'): 23, ('confirmed', 'inconclusive'): 12, ('confirmed', 'confirmed'): 16, ('inconclusive', 'confirmed'): 9, ('inconclusive', 'no effect'): 13, ('confirmed', 'no effect'): 1}

check_program.py on the programs (last lines):
05_verification/replay_night9_fallcalmwide_run/verdicts/077-01_choppy-agitated-wide-low-close-rebound_1d/measure.py: computes a regime: no; reads the regime columns: no
05_verification/replay_night9_fallcalmwide_run/verdicts/077-03.d1.b1_widest-low-close-next-day-rebound_1d/measure.py: computes a regime: no; reads the regime columns: no
05_verification/replay_night9_fallcalmwide_run/verdicts/077-03.d1_choppy-agitated-low-close-rebound_1d/measure.py: computes a regime: no; reads the regime columns: no
programs: 74; computing a regime: 17; reading the regime columns: 16

The same book under several names (read_pinned.py), their statuses:
  035-01_falling-agitated-scaled-fall-rebo: inconclusive; 051-01_falling-agitated-scaled-fall-next: inconclusive; 038-02_agitated-fall-vs-swing-rebound_1d: inconclusive
  047-01_falling-agitated-daily-fall-rebou: inconclusive; 038-01_agitated-fall-next-day-rebound_1d: inconclusive
  058-02.b1.b2.b1.b2.b2.e2_choppy-calm-edg: no effect; 058-02.b2.b1_calm-range-continuation-mor: no effect
  077-01.b1.b2.b1_choppy-calm-large-rises-: inconclusive; 077-01.b1_swing-rise-carry-more-coins_1d: inconclusive

confirmed and paying: 25 (confirmed.txt)
