# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 149 | 0.002072 | 24.793 |
| w13 | 112 | -0.005714 | -18.607 |
| w14 | 154 | 0.012683 | 7.065 |
| w15 | 149 | -0.020839 | -8.527 |
| w16 | 231 | -0.000154 | 19.298 |
| w17 | 209 | -0.007622 | -5.526 |
| w18 | 185 | 0.025654 | -14.946 |
| w19 | 123 | 0.00377 | -24.019 |
| w20 | 114 | -0.000904 | -18.584 |
| w21 | 149 | 0.016169 | -6.914 |
| w22 | 158 | 0.038353 | -3.458 |
| w23 | 74 | 0.012208 | -11.282 |
| w24 | 176 | 0.002796 | -23.133 |
| w25 | 172 | 0.032882 | -0.278 |
| w26 | 109 | 0.002277 | -30.264 |
| w27 | 163 | 0.012387 | -5.596 |
| w28 | 121 | 0.017545 | -17.331 |
| w29 | 162 | 0.03151 | 0.005 |
| w30 | 86 | -0.006971 | -33.922 |
| w31 | 194 | 0.036683 | -8.155 |
| w32 | 147 | -0.001257 | -32.977 |

