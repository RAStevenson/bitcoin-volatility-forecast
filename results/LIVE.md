# Daily record (generated)

Forecast days scored: 121. Resolved rows: 23160. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    118 |         0.1062 | 0.3294 |  0.4728 |  0.8711 |                 0.2305 |      0.1887 |      0.3358 |
| gbm                  |    121 |         0.1085 | 0.336  |  0.4346 |  0.8354 |                 0.2208 |      0.1878 |      0.3392 |
| sarima               |    121 |         0.1159 | 0.3597 |  0.5537 |  0.9091 |                 0.164  |      0.225  |      0.2083 |
| har_seasonal         |    121 |         0.1235 | 0.3901 |  0.4483 |  0.8705 |                 0.1129 |      0.2372 |      0.1655 |
| prophet              |    121 |         0.1258 | 0.3827 |  0.5017 |  0.8471 |                 0.0849 |      0.2643 |      0.0701 |
| har                  |    121 |         0.1264 | 0.3996 |  0.4804 |  0.875  |                 0.1038 |      0.2409 |      0.1523 |
| persistence          |    121 |         0.1422 | 0.4456 |  0.52   |  0.9053 |                 0      |      0.2842 |      0      |
| seasonal_persistence |    121 |         0.1552 | 0.4791 |  0.468  |  0.8712 |                -0.1288 |      0.3169 |     -0.115  |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 41 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1133.

Matched on the 118 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.26 on the hourly pinball loss (95% interval 0.20 to 0.32) and 0.34 on the day-level error (0.20 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

