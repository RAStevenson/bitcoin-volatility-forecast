# Daily record (generated)

Forecast days scored: 147. Resolved rows: 28136. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    144 |         0.1062 | 0.3303 |  0.4644 |  0.866  |                 0.2219 |      0.1943 |      0.3192 |
| gbm                  |    147 |         0.1082 | 0.3324 |  0.4297 |  0.8197 |                 0.2135 |      0.1886 |      0.3395 |
| sarima               |    147 |         0.1147 | 0.3545 |  0.5655 |  0.9121 |                 0.1632 |      0.2206 |      0.2273 |
| har_seasonal         |    147 |         0.1209 | 0.382  |  0.4629 |  0.8789 |                 0.1212 |      0.2329 |      0.1843 |
| har                  |    147 |         0.1236 | 0.3906 |  0.4901 |  0.8854 |                 0.112  |      0.2363 |      0.1724 |
| prophet              |    147 |         0.1306 | 0.3961 |  0.4955 |  0.8434 |                 0.0382 |      0.2864 |     -0.003  |
| persistence          |    147 |         0.14   | 0.4386 |  0.5263 |  0.9092 |                 0      |      0.2856 |      0      |
| seasonal_persistence |    147 |         0.1517 | 0.4697 |  0.4751 |  0.8806 |                -0.1153 |      0.3085 |     -0.0863 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 67 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1107.

Matched on the 143 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.32 on the day-level error (0.19 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

