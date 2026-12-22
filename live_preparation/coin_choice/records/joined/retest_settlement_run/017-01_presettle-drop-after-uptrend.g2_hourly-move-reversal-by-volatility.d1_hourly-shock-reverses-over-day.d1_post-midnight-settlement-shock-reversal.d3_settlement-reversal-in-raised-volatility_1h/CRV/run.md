# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.d3_settlement-reversal-in-raised-volatility_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 209 | 0.011624 | 40.174 |
| w17 | 196 | 0.00865 | 10.26 |
| w18 | 217 | 0.017076 | -25.585 |
| w19 | 207 | 0.038931 | 13.429 |
| w20 | 174 | 0.008021 | 40.069 |
| w21 | 143 | 0.008886 | -57.638 |
| w22 | 199 | 0.006313 | 7.771 |
| w23 | 213 | 0.028553 | -29.547 |
| w24 | 203 | 0.03065 | -48.604 |
| w25 | 201 | 0.042618 | -33.594 |
| w26 | 219 | 0.00938 | -34.899 |
| w27 | 216 | -0.001794 | 2.944 |
| w28 | 195 | 0.018123 | 14.939 |
| w29 | 209 | 0.02434 | -22.946 |
| w30 | 200 | -0.023353 | 6.151 |
| w31 | 207 | -0.011883 | -29.271 |
| w32 | 215 | -0.024708 | -57.679 |

