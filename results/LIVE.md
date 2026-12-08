# Daily record (generated)

Forecast days scored: 126. Resolved rows: 24120. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    123 |         0.1074 | 0.3333 |  0.4719 |  0.8699 |                 0.229  |      0.1947 |      0.3227 |
| gbm                  |    126 |         0.1111 | 0.3421 |  0.4309 |  0.8267 |                 0.2095 |      0.195  |      0.3216 |
| sarima               |    126 |         0.1182 | 0.3666 |  0.5479 |  0.9038 |                 0.1551 |      0.2317 |      0.1941 |
| har_seasonal         |    126 |         0.1245 | 0.3928 |  0.4497 |  0.869  |                 0.1138 |      0.2407 |      0.1629 |
| har                  |    126 |         0.1274 | 0.4024 |  0.4802 |  0.8733 |                 0.1037 |      0.2448 |      0.1487 |
| prophet              |    126 |         0.1352 | 0.4065 |  0.4878 |  0.8307 |                 0.0239 |      0.2903 |     -0.0097 |
| persistence          |    126 |         0.1431 | 0.4474 |  0.5212 |  0.9018 |                 0      |      0.2875 |      0      |
| seasonal_persistence |    126 |         0.1565 | 0.483  |  0.4659 |  0.8684 |                -0.1289 |      0.3199 |     -0.1128 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 46 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1198.

Matched on the 123 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.19 to 0.32) and 0.32 on the day-level error (0.18 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

