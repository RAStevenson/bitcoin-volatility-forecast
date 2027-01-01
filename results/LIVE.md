# Daily record (generated)

Forecast days scored: 150. Resolved rows: 28712. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    147 |         0.1065 | 0.3311 |  0.4617 |  0.8633 |                 0.2195 |      0.1953 |      0.3161 |
| gbm                  |    150 |         0.1082 | 0.3325 |  0.4292 |  0.8174 |                 0.2124 |      0.1887 |      0.3394 |
| sarima               |    150 |         0.1144 | 0.3537 |  0.5667 |  0.913  |                 0.1644 |      0.2197 |      0.2306 |
| har_seasonal         |    150 |         0.1207 | 0.3814 |  0.4634 |  0.8802 |                 0.1219 |      0.2322 |      0.187  |
| har                  |    150 |         0.1234 | 0.3897 |  0.4911 |  0.8861 |                 0.1131 |      0.2355 |      0.1754 |
| prophet              |    150 |         0.1316 | 0.4002 |  0.4892 |  0.8416 |                 0.0288 |      0.2921 |     -0.0228 |
| persistence          |    150 |         0.1399 | 0.4382 |  0.5272 |  0.9094 |                 0      |      0.2856 |      0      |
| seasonal_persistence |    150 |         0.1513 | 0.4685 |  0.4758 |  0.8807 |                -0.1138 |      0.3067 |     -0.0798 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 70 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1107.

Matched on the 146 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.24 on the hourly pinball loss (95% interval 0.18 to 0.30) and 0.32 on the day-level error (0.19 to 0.44). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

