# Daily record (generated)

Forecast days scored: 131. Resolved rows: 25080. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    128 |         0.1077 | 0.3344 |  0.4688 |  0.8665 |                 0.2247 |      0.1944 |      0.3268 |
| gbm                  |    131 |         0.1103 | 0.3392 |  0.4329 |  0.8247 |                 0.2133 |      0.1926 |      0.3332 |
| sarima               |    131 |         0.1173 | 0.3634 |  0.5528 |  0.9065 |                 0.1599 |      0.2287 |      0.2083 |
| har_seasonal         |    131 |         0.1235 | 0.3894 |  0.4536 |  0.8718 |                 0.1189 |      0.2376 |      0.1774 |
| har                  |    131 |         0.1265 | 0.3998 |  0.4819 |  0.8763 |                 0.1074 |      0.2412 |      0.165  |
| prophet              |    131 |         0.1332 | 0.4002 |  0.4981 |  0.8359 |                 0.037  |      0.2826 |      0.0216 |
| persistence          |    131 |         0.1427 | 0.447  |  0.5194 |  0.903  |                 0      |      0.2888 |      0      |
| seasonal_persistence |    131 |         0.1553 | 0.4797 |  0.4676 |  0.8718 |                -0.1226 |      0.3184 |     -0.1023 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 51 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1168.

Matched on the 128 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.32) and 0.33 on the day-level error (0.19 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

