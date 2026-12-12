# Daily record (generated)

Forecast days scored: 130. Resolved rows: 24888. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    127 |         0.1077 | 0.3342 |  0.4705 |  0.8668 |                 0.2263 |      0.1943 |      0.3295 |
| gbm                  |    130 |         0.1104 | 0.3397 |  0.4321 |  0.826  |                 0.2138 |      0.1931 |      0.3334 |
| sarima               |    130 |         0.1174 | 0.3636 |  0.5529 |  0.9058 |                 0.1604 |      0.2284 |      0.2116 |
| har_seasonal         |    130 |         0.1236 | 0.3897 |  0.4529 |  0.8715 |                 0.1197 |      0.2376 |      0.1801 |
| har                  |    130 |         0.1267 | 0.4002 |  0.4821 |  0.8753 |                 0.1081 |      0.2411 |      0.1678 |
| prophet              |    130 |         0.1335 | 0.4012 |  0.4965 |  0.8349 |                 0.0363 |      0.2843 |      0.0188 |
| persistence          |    130 |         0.143  | 0.4479 |  0.5186 |  0.9026 |                 0      |      0.2897 |      0      |
| seasonal_persistence |    130 |         0.1553 | 0.4793 |  0.4689 |  0.8712 |                -0.1206 |      0.3174 |     -0.0955 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 50 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1173.

Matched on the 127 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.32) and 0.33 on the day-level error (0.19 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

