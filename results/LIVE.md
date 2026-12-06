# Daily record (generated)

Forecast days scored: 124. Resolved rows: 23736. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    121 |         0.1079 | 0.335  |  0.4687 |  0.8688 |                 0.2294 |      0.1949 |      0.3302 |
| gbm                  |    124 |         0.1115 | 0.3438 |  0.4335 |  0.8293 |                 0.2102 |      0.1963 |      0.3255 |
| sarima               |    124 |         0.1185 | 0.3671 |  0.5487 |  0.9032 |                 0.1578 |      0.2321 |      0.2025 |
| har_seasonal         |    124 |         0.1252 | 0.3952 |  0.4459 |  0.8669 |                 0.1133 |      0.2441 |      0.1611 |
| har                  |    124 |         0.1281 | 0.4051 |  0.4761 |  0.8716 |                 0.1034 |      0.248  |      0.1476 |
| prophet              |    124 |         0.1353 | 0.4061 |  0.4896 |  0.8296 |                 0.029  |      0.2895 |      0.005  |
| persistence          |    124 |         0.1439 | 0.4505 |  0.5175 |  0.9005 |                 0      |      0.291  |      0      |
| seasonal_persistence |    124 |         0.1572 | 0.4849 |  0.4651 |  0.8666 |                -0.1283 |      0.3188 |     -0.0956 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 44 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1214.

Matched on the 121 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.26 on the hourly pinball loss (95% interval 0.19 to 0.33) and 0.33 on the day-level error (0.19 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

