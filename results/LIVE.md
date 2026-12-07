# Daily record (generated)

Forecast days scored: 125. Resolved rows: 23928. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    122 |         0.1076 | 0.3338 |  0.471  |  0.8695 |                 0.2294 |      0.1944 |      0.328  |
| gbm                  |    125 |         0.1114 | 0.3431 |  0.432  |  0.8273 |                 0.2087 |      0.1962 |      0.3221 |
| sarima               |    125 |         0.1185 | 0.3673 |  0.547  |  0.9033 |                 0.1555 |      0.2322 |      0.1975 |
| har_seasonal         |    125 |         0.1249 | 0.3939 |  0.4477 |  0.868  |                 0.1132 |      0.2425 |      0.162  |
| har                  |    125 |         0.1277 | 0.4035 |  0.479  |  0.8727 |                 0.1035 |      0.2465 |      0.148  |
| prophet              |    125 |         0.1356 | 0.4076 |  0.4863 |  0.8293 |                 0.0231 |      0.2913 |     -0.0069 |
| persistence          |    125 |         0.1434 | 0.4486 |  0.52   |  0.9013 |                 0      |      0.2894 |      0      |
| seasonal_persistence |    125 |         0.1569 | 0.4843 |  0.4647 |  0.8673 |                -0.1302 |      0.3202 |     -0.1066 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 45 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1209.

Matched on the 122 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.19 to 0.32) and 0.33 on the day-level error (0.18 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

