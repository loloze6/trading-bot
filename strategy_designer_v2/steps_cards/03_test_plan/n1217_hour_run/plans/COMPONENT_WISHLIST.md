# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03.b1.g3_busy-hour-deep-fall-rebound_1h
- Component: busy-hours scaled fall: max(0, −(close[t]/close[t-4] − 1)) / mean abs 4-bar return over 720 bars × (mean volume of the move's 4 clock-hour slots on the prior 30 days / mean volume of those 30 days), from close and volume; 0 without a fall, growing with the depth of the fall in usual 4-hour moves and with how much busier those hours habitually trade than the day | measures: comparison
