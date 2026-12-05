# Daily record (generated)

Forecast days scored: 123. Resolved rows: 23544. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    120 |         0.108  | 0.3352 |  0.4681 |  0.8681 |                 0.2159 |      0.1949 |      0.3105 |
| gbm                  |    123 |         0.1117 | 0.3444 |  0.4302 |  0.8279 |                 0.196  |      0.1975 |      0.3018 |
| sarima               |    123 |         0.1187 | 0.3674 |  0.5484 |  0.9024 |                 0.142  |      0.2329 |      0.1767 |
| har_seasonal         |    123 |         0.1257 | 0.3969 |  0.4428 |  0.8659 |                 0.095  |      0.2454 |      0.1323 |
| har                  |    123 |         0.1286 | 0.4066 |  0.4736 |  0.8706 |                 0.0856 |      0.2499 |      0.1164 |
| prophet              |    123 |         0.1316 | 0.3972 |  0.4936 |  0.8364 |                 0.04   |      0.28   |      0.01   |
| persistence          |    123 |         0.1417 | 0.4442 |  0.5217 |  0.9062 |                 0      |      0.2829 |      0      |
| seasonal_persistence |    123 |         0.1568 | 0.4838 |  0.4654 |  0.8675 |                -0.1443 |      0.3179 |     -0.1239 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 43 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1221.

Matched on the 120 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.24 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.31 on the day-level error (0.17 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

