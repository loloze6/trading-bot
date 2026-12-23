# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: SHIB as SHIBUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- SHIBUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 130 | 0.046232 | 5.152 |
| w21 | 107 | 0.017679 | 0.05 |
| w22 | 175 | 0.013997 | -10.544 |
| w23 | 143 | 0.025592 | -0.148 |
| w24 | 222 | 0.002209 | -27.759 |
| w25 | 130 | -0.000472 | -2.672 |
| w26 | 117 | 0.009362 | -22.786 |
| w27 | 158 | 0.014831 | 13.47 |
| w28 | 161 | 0.006738 | -16.551 |
| w29 | 211 | 0.012028 | -6.437 |
| w30 | 143 | -0.000856 | -22.61 |
| w31 | 169 | -0.001819 | -25.282 |
| w32 | 182 | 0.003259 | -24.936 |

