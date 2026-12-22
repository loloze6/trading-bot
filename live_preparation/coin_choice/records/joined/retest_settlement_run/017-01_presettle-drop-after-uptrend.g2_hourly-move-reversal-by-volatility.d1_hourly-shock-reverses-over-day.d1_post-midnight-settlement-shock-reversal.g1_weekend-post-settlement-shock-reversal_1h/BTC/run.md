# Backtest of 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal.g1_weekend-post-settlement-shock-reversal_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BTC as BTCUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 48 | -0.014057 | -10.354 |
| w2 | 58 | 0.008865 | -22.016 |
| w3 | 47 | -0.001599 | 23.837 |
| w4 | 62 | 0.003689 | 15.881 |
| w5 | 58 | -0.010272 | 5.615 |
| w6 | 61 | -0.023698 | 4.15 |
| w7 | 56 | -0.01259 | 1.465 |
| w8 | 60 | 0.00305 | 20.619 |
| w9 | 52 | 0.001087 | 31.386 |
| w10 | 57 | 0.002659 | -1.827 |
| w11 | 60 | 0.004384 | 6.706 |
| w12 | 63 | -0.085307 | 1.621 |
| w13 | 58 | -0.0092 | -15.646 |
| w14 | 62 | 0.004292 | 19.129 |
| w15 | 61 | 0.009061 | -5.831 |
| w16 | 63 | 0.002851 | 25.687 |
| w17 | 64 | 0.009377 | 20.696 |
| w18 | 60 | 0.00112 | -22.056 |
| w19 | 61 | 0.00843 | -4.661 |
| w20 | 58 | 0.005598 | 6.295 |
| w21 | 58 | 0.005754 | -0.373 |
| w22 | 62 | -0.009208 | -2.501 |
| w23 | 56 | 0.024609 | 3.726 |
| w24 | 58 | -0.000235 | -8.369 |
| w25 | 53 | 0.003685 | -4.136 |
| w26 | 58 | 0.009663 | -3.847 |
| w27 | 55 | -0.002455 | -5.874 |
| w28 | 48 | 0.018004 | 9.311 |
| w29 | 60 | 0.008788 | -4.295 |
| w30 | 53 | 0.003788 | 16.522 |
| w31 | 58 | 0.018491 | 5.064 |
| w32 | 57 | -0.001507 | -1.782 |

