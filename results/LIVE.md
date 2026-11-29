# Daily record (generated)

Forecast days scored: 117. Resolved rows: 22392. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    114 |         0.1057 | 0.3287 |  0.4711 |  0.8699 |                 0.2325 |      0.1873 |      0.333  |
| gbm                  |    117 |         0.1084 | 0.3355 |  0.4363 |  0.8348 |                 0.2199 |      0.185  |      0.342  |
| sarima               |    117 |         0.116  | 0.3605 |  0.5509 |  0.9092 |                 0.1612 |      0.2259 |      0.1963 |
| har_seasonal         |    117 |         0.1235 | 0.3904 |  0.4455 |  0.8697 |                 0.1103 |      0.2365 |      0.1587 |
| har                  |    117 |         0.1264 | 0.4003 |  0.4761 |  0.8743 |                 0.1004 |      0.24   |      0.146  |
| prophet              |    117 |         0.1264 | 0.3848 |  0.4964 |  0.8451 |                 0.0785 |      0.2684 |      0.0453 |
| persistence          |    117 |         0.1417 | 0.4442 |  0.5217 |  0.9053 |                 0      |      0.2811 |      0      |
| seasonal_persistence |    117 |         0.1554 | 0.4799 |  0.4676 |  0.87   |                -0.1324 |      0.3194 |     -0.1361 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 37 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1132.

Matched on the 114 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.26 on the hourly pinball loss (95% interval 0.20 to 0.32) and 0.33 on the day-level error (0.19 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

