# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | 0.060391 | 0.0 |
| w2 | 49 | -0.029598 | -1.756 |
| w3 | 5 | 0.024199 | -0.783 |
| w4 | 77 | -0.005085 | -9.557 |
| w5 | 226 | 0.014685 | 47.803 |
| w6 | 230 | 0.022825 | 96.993 |
| w7 | 73 | 0.003671 | -8.407 |
| w8 | 140 | 0.033872 | -7.073 |
| w9 | 158 | 0.010518 | -13.856 |
| w10 | 164 | -0.000939 | -0.804 |
| w11 | 152 | 0.012659 | 0.271 |
| w12 | 174 | -0.002683 | 5.09 |
| w13 | 220 | 0.019649 | 11.318 |
| w14 | 177 | 0.013317 | 6.949 |
| w15 | 253 | -0.012263 | -1.844 |
| w16 | 244 | 0.013232 | 3.104 |
| w17 | 202 | 0.004716 | 13.541 |
| w18 | 177 | -0.016731 | -6.497 |
| w19 | 122 | 0.039109 | -0.677 |
| w20 | 114 | -0.002781 | -14.725 |
| w21 | 174 | -0.012879 | 0.799 |
| w22 | 209 | 0.006816 | -9.437 |
| w23 | 121 | 0.010106 | -14.38 |
| w24 | 159 | 0.054819 | -1.61 |
| w25 | 173 | 0.037389 | 28.815 |
| w26 | 119 | 0.014769 | -12.449 |
| w27 | 222 | 0.003136 | 33.49 |
| w28 | 131 | 0.011529 | -3.471 |
| w29 | 156 | -0.009587 | 8.63 |
| w30 | 142 | -0.021275 | -19.128 |
| w31 | 155 | 0.027076 | -21.897 |
| w32 | 149 | -0.017942 | -12.684 |

