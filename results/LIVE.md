# Daily record (generated)

Forecast days scored: 141. Resolved rows: 26984. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    138 |         0.1064 | 0.3301 |  0.4689 |  0.8686 |                 0.2236 |      0.193  |      0.3196 |
| gbm                  |    141 |         0.1089 | 0.3342 |  0.433  |  0.8226 |                 0.2119 |      0.1898 |      0.3313 |
| sarima               |    141 |         0.1154 | 0.3564 |  0.5639 |  0.9107 |                 0.1604 |      0.2209 |      0.2215 |
| har_seasonal         |    141 |         0.1217 | 0.3839 |  0.461  |  0.877  |                 0.1186 |      0.2333 |      0.1778 |
| har                  |    141 |         0.1245 | 0.3931 |  0.4891 |  0.8826 |                 0.1086 |      0.2371 |      0.1646 |
| prophet              |    141 |         0.1306 | 0.3943 |  0.5009 |  0.8436 |                 0.0406 |      0.2785 |      0.0186 |
| persistence          |    141 |         0.1405 | 0.4395 |  0.5272 |  0.9078 |                 0      |      0.2838 |      0      |
| seasonal_persistence |    141 |         0.1529 | 0.4725 |  0.4746 |  0.8769 |                -0.1209 |      0.3079 |     -0.0915 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 61 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1125.

Matched on the 137 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.32 on the day-level error (0.18 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

