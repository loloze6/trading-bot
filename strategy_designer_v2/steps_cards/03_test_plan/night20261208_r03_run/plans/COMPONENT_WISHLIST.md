# Component wish list

One block per idea that needs components the catalogue does not have.

## 114-01_month-end-volume-lifts-start_1d
- Component: DaysToMonthEndComponent: the number of days from the coming bar's start (`timestamp` plus one bar's spacing, UTC) to the next first day of a month; it reads 0 when the coming bar opens a new month, so the current bar is the month's last day, and it falls by one each day toward the turn | measures: situation
- Component: SameWeekdayVolumeRatioComponent: volume[t] / mean(volume[t-7], volume[t-14], ..., volume[t-7·`weeks`]) with `weeks` 12, read from `volume` on daily bars (`step` 7 bars); 1 at usual same-weekday volume, growing as the day trades heavier | measures: comparison

## 114-02_month-start-volume-lifts-price_1d
- Component: DayOfMonthComponent: the UTC day of the month (1 to 31) of the current bar, from `timestamp`, rising by one each day and returning to 1 at each new month; it is a regime measure for a rule `between` 0.5 and 1.5 | measures: situation
- Component: SameWeekdayVolumeRatioComponent: volume[t] / mean(volume[t-7], volume[t-14], ..., volume[t-7·`weeks`]) with `weeks` 12 on 1d bars (bar t excluded from its base), from `volume`; it is 1 at the usual same-weekday volume and grows continuously as the day trades heavier (a "log" or "centred" form would give 0 at usual) | measures: comparison
