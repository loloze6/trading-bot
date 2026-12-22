# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 14 of 32 windows run. 18 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w19 | 74 | 0.015999 | -0.004 |
| w20 | 91 | -0.015477 | 4.153 |
| w21 | 86 | 0.021992 | 6.503 |
| w22 | 200 | 0.044083 | 28.798 |
| w23 | 116 | 0.039344 | -5.074 |
| w24 | 177 | 0.010903 | 26.369 |
| w25 | 158 | 0.007562 | -33.079 |
| w26 | 158 | 0.028531 | -13.874 |
| w27 | 194 | -0.004755 | -0.606 |
| w28 | 138 | 0.017436 | -14.407 |
| w29 | 175 | -0.000586 | -21.313 |
| w30 | 115 | -0.004807 | -25.324 |
| w31 | 169 | 0.04941 | -12.813 |
| w32 | 219 | -0.02925 | -7.53 |

