# Quantitative Research Report
## Cross-Sectional Stock Return Prediction Using Price and Volume Features

### 1. Executive Summary

This research investigates whether historical price and volume information can predict future cross-sectional stock returns. Ten features were developed and tested against five forward-return horizons: 1, 5, 21, 63 and 126 trading days.

The strongest result was 63-day momentum against the 126-day forward-return horizon, achieving a mean daily Spearman IC of 0.0621, ICIR of 0.8925 and Newey-West t-statistic of 4.20.

The signal also produced a 6.71 percentage-point top-minus-bottom quintile spread. However, its predictive performance weakened in the final time block.

### 2. Dataset and Methodology

The dataset contains 868,116 daily observations across 876 anonymized stocks and 991 trading days.

Data quality checks found:
- No missing values in the original dataset.
- No exact duplicate rows or duplicate stock-date records.
- Positive OHLC prices and non-negative volume.
- Consistent trading-day sequences across stocks.

Forward returns were calculated as:

`Target(t,h) = Close(t+1+h) / Close(t+1) - 1`

All features use information available up to and including day t.

### 3. Feature Engineering

Ten features were developed:

1. Momentum: 5, 21 and 63 days.
2. Reversal: 1 and 5 days.
3. Volatility: 21 and 63 days.
4. Volume ratio: 21 days.
5. Volume momentum: 5 days.
6. Volume volatility: 21 days.

Each feature was tested against all five forward-return horizons, producing 50 feature-target combinations.

### 4. Mean Information Coefficient Results

The table presents mean daily Spearman IC for all features and target horizons.

| Feature | 1-day | 5-day | 21-day | 63-day | 126-day |
|---|---:|---:|---:|---:|---:|
| Momentum 5 | -0.0266 | -0.0322 | -0.0040 | 0.0041 | 0.0115 |
| Momentum 21 | -0.0155 | -0.0088 | 0.0011 | 0.0187 | 0.0311 |
| Momentum 63 | -0.0090 | -0.0008 | 0.0190 | 0.0438 | **0.0621** |
| Reversal 1 | 0.0211 | 0.0213 | 0.0056 | 0.0005 | -0.0024 |
| Reversal 5 | 0.0266 | 0.0322 | 0.0040 | -0.0041 | -0.0115 |
| Volatility 21 | -0.0371 | -0.0275 | -0.0052 | 0.0118 | 0.0368 |
| Volatility 63 | -0.0375 | -0.0313 | -0.0138 | 0.0061 | 0.0371 |
| Volume Momentum 5 | -0.0175 | -0.0148 | 0.0001 | 0.0005 | -0.0010 |
| Volume Ratio 21 | -0.0146 | -0.0099 | 0.0086 | 0.0038 | 0.0018 |
| Volume Volatility 21 | -0.0205 | -0.0189 | -0.0179 | -0.0025 | 0.0092 |

The strongest mean IC was observed for 63-day momentum against the 126-day target.

### 5. Predictive Performance and Quintile Analysis

| Feature and Target | Mean IC | ICIR | Newey-West t-stat |
|---|---:|---:|---:|
| Momentum 63 – 126-day | 0.0621 | 0.8925 | 4.20 |
| Momentum 63 – 63-day | 0.0438 | 0.6156 | 3.23 |
| Momentum 21 – 126-day | 0.0311 | 0.3882 | 3.28 |
| Reversal 5 – 5-day | 0.0322 | 0.3403 | 6.47 |
| Reversal 1 – 1-day | 0.0211 | 0.2483 | 7.81 |

For 63-day momentum against the 126-day target, the mean forward returns by quintile were:

| Quintile | Mean Return |
|---|---:|
| Q1 | 14.77% |
| Q2 | 15.77% |
| Q3 | 17.05% |
| Q4 | 18.24% |
| Q5 | 21.48% |

The top-minus-bottom spread was 6.71 percentage points, with a monotonic increase across all five quintiles.

### 6. Correlation, Turnover and Robustness

The 5-day momentum and 5-day reversal features had a correlation of -1.00 because they are exact opposites. The 21-day and 63-day volatility features had a correlation of 0.777.

Average daily top-quintile membership turnover for the selected momentum signal was 8.39%.

A winsorization test clipped 63-day momentum at its pooled 1st and 99th percentiles. Mean IC changed only from 0.062097 to 0.062099, suggesting that extreme feature values did not materially drive the measured IC.

### 7. Time Stability

The 63-day momentum signal against the 126-day target showed the following mean IC across consecutive time blocks:

| Block | Mean IC |
|---|---:|
| 1 | 0.0697 |
| 2 | 0.0473 |
| 3 | 0.1062 |
| 4 | -0.0145 |

The negative result in the final block indicates that the relationship was not stable throughout the full sample.

### 8. Selected Signal

The selected signal is 63-day price momentum:

`Score(t) = Close(t) / Close(t-63) - 1`

A higher score indicates stronger recent price momentum. Stocks are ranked in descending order of the score.

The implementation is available in `stock_signal.py` through the required `signal(prices)` function, returning `day`, `stock_id` and `score`.

### 9. Limitations and Conclusion

The analysis identifies 63-day momentum as the strongest candidate among the tested features for predicting 126-day forward cross-sectional returns.

Limitations include:
- Predictive performance weakened in the final time block.
- Longer-horizon forward returns overlap.
- Transaction costs and market impact were not modelled.
- Anonymized stock identifiers prevent independent verification of corporate actions.
- Historical predictive relationships may not persist in future markets.

Overall, 63-day momentum is the preferred signal based on the tested historical evidence. Further out-of-sample validation and realistic portfolio backtesting are necessary before practical deployment.