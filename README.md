# Quantitative Equity Research: Cross-Sectional Return Prediction

**Research Assignment – PlusWealth Capital Management**

---

## 1. Executive Summary

This project investigates the predictive relationship between historical market data and future equity returns using a cross-sectional quantitative research framework.

The primary objective is to identify price- and volume-based characteristics that help distinguish stocks with relatively stronger future returns from those with weaker future returns.

Using daily OHLCV data for 876 anonymized stocks across 991 trading days, the research develops and evaluates ten quantitative features across five forward-return horizons: 1, 5, 21, 63, and 126 trading days.

The research includes:

- Historical data inspection and quality validation.
- Forward-return target construction.
- Price- and volume-based feature engineering.
- Daily cross-sectional Spearman Information Coefficient (IC) analysis.
- Feature correlation analysis.
- Newey-West adjusted statistical significance testing.
- Quintile portfolio analysis and monotonicity evaluation.
- Top-quintile turnover analysis.
- IC stability analysis across consecutive 250-trading-day blocks.
- Robustness testing through winsorization of extreme feature values.

### Primary Research Finding

The 63-day momentum feature demonstrated the strongest average cross-sectional predictive relationship with the 126-trading-day forward-return target among the tested features.

| Evaluation Metric | Result |
|---|---:|
| Selected feature | 63-Day Momentum |
| Selected prediction horizon | 126 Trading Days |
| Mean Spearman IC | 0.0621 |
| IC Information Ratio (ICIR) | 0.8925 |
| Newey-West t-statistic | 4.1956 |
| Top-minus-bottom quintile spread | 6.71% |
| Average daily top-quintile turnover | 8.39% |

These results indicate a positive historical cross-sectional relationship. They should not be interpreted as evidence of guaranteed or live-trading profitability.

---

## 2. Research Objective

The central research question is:

**Can historical price and volume characteristics identify stocks that are more likely to outperform other stocks over future investment horizons?**

The research evaluates whether different market characteristics contain useful information about subsequent stock returns.

The analysis focuses on three broad categories:

1. **Momentum and reversal:** Whether historical price movements contain information about future relative performance.
2. **Volatility:** Whether historical price variability is associated with subsequent returns.
3. **Volume characteristics:** Whether changes in trading activity provide additional predictive information.

The final objective is to select a signal based on its predictive strength, statistical evidence, portfolio-level diagnostics, robustness, and stability.

---

## 3. Dataset Overview

The research uses the anonymized daily stock market dataset supplied for the assignment.

| Dataset Attribute | Description |
|---|---|
| Number of stocks | 876 |
| Number of trading days | 991 |
| Total observations | 868,116 |
| Data frequency | Daily |
| Data structure | Stock-level OHLCV observations |
| Stock identifiers | Anonymized stock IDs |

### Dataset Fields

The dataset contains the following market information:

- `day`: Trading-day identifier.
- `stock_id`: Anonymized stock identifier.
- `open`: Opening price.
- `high`: Highest price.
- `low`: Lowest price.
- `close`: Closing price.
- `volume`: Trading volume.

The original volume field was standardized to `volume` during preprocessing.

### Data Quality Checks

Before conducting the analysis, the dataset was inspected for:

- Missing observations.
- Exact duplicate records.
- Duplicate stock-day combinations.
- Non-positive OHLC prices.
- Negative trading volume.
- Inconsistent OHLC relationships.
- Stock-level observation consistency.

The initial validation found no missing values, exact duplicates, duplicate stock-day combinations, or violations in the checked OHLC and volume conditions.

Each stock contained 991 observations with a consistent trading-day sequence.

No missing market values were artificially filled during preprocessing.

---

## 4. Forward-Return Target Construction

Five forward-return targets were constructed to evaluate predictive relationships across different investment horizons.

The target calculation follows the assignment's one-trading-day execution gap:

\[
R_{i,t,h} =
\frac{Close_{i,t+1+h}}{Close_{i,t+1}} - 1
\]

Where:

- \(i\) represents the stock.
- \(t\) represents the current trading day.
- \(h\) represents the prediction horizon.
- \(Close_{i,t+1}\) is the next trading day's closing price.
- \(Close_{i,t+1+h}\) is the closing price at the end of the forward horizon.

### Evaluated Horizons

| Target | Forward Horizon |
|---|---:|
| `target_1d` | 1 trading day |
| `target_5d` | 5 trading days |
| `target_21d` | 21 trading days |
| `target_63d` | 63 trading days |
| `target_126d` | 126 trading days |

The one-day execution gap helps avoid assuming that a signal calculated using the current day's closing price can be executed at that same closing price.

Target values unavailable near the end of each stock's history were retained as missing values rather than replaced with zero.

---

## 5. Feature Engineering

Ten features were developed using historical price and volume information.

All features are calculated using information available up to and including the current trading day.

### 5.1 Momentum Features

Momentum measures the historical price appreciation or depreciation of a stock.

**5-Day Momentum**

\[
M_{5} = \frac{Close_t}{Close_{t-5}} - 1
\]

**21-Day Momentum**

\[
M_{21} = \frac{Close_t}{Close_{t-21}} - 1
\]

**63-Day Momentum**

\[
M_{63} = \frac{Close_t}{Close_{t-63}} - 1
\]

These features examine whether historical price strength is associated with future relative performance.

### 5.2 Reversal Features

Reversal features measure the negative of recent price returns.

- `reversal_1`: Negative one-day price return.
- `reversal_5`: Negative five-day price return.

These features examine whether recent price movements are followed by short-term reversals.

### 5.3 Volatility Features

Volatility is measured using rolling standard deviations of daily stock returns.

- `volatility_21`: Rolling 21-day standard deviation.
- `volatility_63`: Rolling 63-day standard deviation.

These features capture differences in historical price variability.

### 5.4 Volume Features

Three features were constructed to examine trading activity:

- `volume_ratio_21`: Current volume relative to its rolling 21-day average.
- `volume_momentum_5`: Five-day percentage change in volume.
- `volume_volatility_21`: Rolling 21-day standard deviation of daily volume percentage changes.

### Complete Feature List

| Feature | Category | Lookback |
|---|---|---:|
| `momentum_5` | Momentum | 5 days |
| `momentum_21` | Momentum | 21 days |
| `momentum_63` | Momentum | 63 days |
| `reversal_1` | Reversal | 1 day |
| `reversal_5` | Reversal | 5 days |
| `volatility_21` | Volatility | 21 days |
| `volatility_63` | Volatility | 63 days |
| `volume_ratio_21` | Volume | 21 days |
| `volume_momentum_5` | Volume | 5 days |
| `volume_volatility_21` | Volume Volatility | 21 days |

Rolling features naturally contain missing values during their initial lookback periods. These observations were not artificially populated.

---

## 6. Evaluation Methodology

The features were evaluated against all five forward-return targets using daily cross-sectional analysis.

### 6.1 Information Coefficient (IC)

The Information Coefficient measures the relationship between feature scores and subsequent stock returns.

For each trading day, Spearman rank correlation was calculated across stocks with valid feature and target observations.

\[
IC_t = SpearmanCorr(Feature_t, ForwardReturn_t)
\]

The mean daily IC was then calculated across the available evaluation dates.

A positive IC indicates that stocks with higher feature values tend to have higher subsequent returns in the cross-section.

### 6.2 Information Coefficient Information Ratio (ICIR)

ICIR measures the consistency of daily IC observations.

\[
ICIR = \frac{Mean(IC)}{Std(IC)}
\]

The standard deviation is calculated using the sample standard deviation of daily IC values.

A higher positive ICIR indicates a stronger and more consistent average relationship.

### 6.3 Newey-West Statistical Testing

Forward returns overlap across consecutive trading days, particularly for longer prediction horizons.

To account for serial dependence in the daily IC series, Newey-West heteroskedasticity and autocorrelation consistent (HAC) standard errors were calculated.

The lag convention used was:

\[
L = h - 1
\]

Where \(h\) is the forward-return horizon.

For the one-day horizon, the lag is zero.

The resulting t-statistics provide statistical evidence about the mean IC, but do not establish realised portfolio profitability.

### 6.4 Feature Correlation Analysis

Daily cross-sectional Spearman correlations were calculated between the ten features using common valid observations.

The resulting daily correlation matrices were averaged across the available trading days.

This analysis helps identify overlapping information and potential redundancy among candidate signals.

### 6.5 Quintile Portfolio Analysis

Stocks were ranked daily according to each selected feature and divided into five groups.

- Q1: Lowest feature values.
- Q2: Second-lowest group.
- Q3: Middle group.
- Q4: Second-highest group.
- Q5: Highest feature values.

The average forward return of each quintile was calculated.

The top-minus-bottom spread was defined as:

\[
Spread = Return_{Q5} - Return_{Q1}
\]

A monotonic increase in returns from Q1 to Q5 provides additional evidence of a useful ranking relationship.

### 6.6 Turnover Analysis

Daily top-quintile membership turnover was calculated for the selected 63-day momentum feature.

The calculation measures the proportion of portfolio membership replaced between consecutive trading days:

\[
Turnover_t =
\frac{Entering_t + Leaving_t}
{2 \times Holdings_t}
\]

This is a membership-based turnover measure under an equal-weighted portfolio convention, not a full transaction-cost or market-impact model.

### 6.7 IC Stability Analysis

To examine whether predictive relationships persisted over time, the daily IC series was divided into consecutive 250-trading-day blocks.

For each feature-target combination, the analysis calculated:

- Mean IC.
- Standard deviation of IC.
- ICIR.
- Number of valid evaluation days.

This helps identify changes in predictive relationships across different historical periods.

---

## 7. Research Results

### 7.1 Feature Predictive Performance

The strongest observed feature-target relationships included:

| Feature | Target | Mean IC | ICIR |
|---|---|---:|---:|
| Momentum 63 | 126-day | 0.0621 | 0.8925 |
| Momentum 63 | 63-day | 0.0438 | 0.6156 |
| Momentum 21 | 126-day | 0.0311 | 0.3882 |
| Reversal 5 | 5-day | 0.0322 | 0.3403 |
| Reversal 1 | 1-day | 0.0211 | 0.2483 |

The 63-day momentum feature produced the strongest mean IC and ICIR against the 126-day target among the evaluated combinations.

### 7.2 Statistical Significance

For 63-day momentum against the 126-day forward-return target:

| Metric | Result |
|---|---:|
| Mean IC | 0.0621 |
| Newey-West t-statistic | 4.1956 |
| Newey-West lag | 125 |
| Valid evaluation days | 801 |

The positive Newey-West t-statistic indicates evidence that the average daily IC is positive after accounting for serial dependence under the selected HAC lag convention.

### 7.3 Quintile Results

The selected feature produced the following average 126-day forward returns:

| Quintile | Average Forward Return |
|---|---:|
| Q1 | 14.77% |
| Q2 | 15.77% |
| Q3 | 17.05% |
| Q4 | 18.24% |
| Q5 | 21.48% |

**Top-minus-bottom spread: 6.71 percentage points.**

The returns increased monotonically from Q1 through Q5, supporting the usefulness of 63-day momentum as a cross-sectional ranking signal in the evaluated sample.

These are average overlapping forward-return diagnostics, not annualized returns or realised investment performance.

### 7.4 Turnover Results

The selected signal produced average daily two-sided top-quintile membership turnover of:

**8.39% across 927 trading-day transitions.**

This provides an indication of how frequently the selected stock group changes.

Actual trading costs, market impact, and portfolio implementation constraints were not modelled.

---

## 8. Feature Correlation and Redundancy

The correlation analysis identified several relationships worth considering when selecting signals.

| Feature Pair | Average Daily Spearman Correlation |
|---|---:|
| Momentum 5 vs Reversal 5 | -1.000 |
| Volatility 21 vs Volatility 63 | 0.777 |
| Volume Ratio 21 vs Volume Momentum 5 | 0.677 |
| Momentum 21 vs Momentum 63 | 0.529 |
| Momentum 5 vs Momentum 21 | 0.432 |

The perfect negative correlation between five-day momentum and five-day reversal is expected because the reversal feature is defined as the negative of the five-day return.

The relatively high correlation between volatility features and between volume features indicates overlapping information.

This supports evaluating features individually before combining them into a composite signal.

---

## 9. Robustness Analysis

The 63-day momentum feature contained some extreme observations.

Its distribution included:

- 1st percentile: approximately -32.32%.
- 99th percentile: approximately +97.59%.
- Maximum observed value: approximately +1,663.14%.

To examine the influence of extreme values, the feature was winsorized using its pooled 1st and 99th percentile thresholds.

| Test | Mean IC |
|---|---:|
| Original 63-day Momentum | 0.062097 |
| Winsorized 63-day Momentum | 0.062099 |

The negligible difference suggests that the observed predictive relationship was not materially driven by extreme feature values under this test.

This robustness check does not independently verify the underlying market-price observations.

---

## 10. Selected Signal and Rationale

Based on the combined evaluation, the selected signal is **63-Day Momentum**, with a **126-trading-day forward-return prediction horizon**.

The score is calculated as:

\[
Score_{i,t} =
\frac{Close_{i,t}}{Close_{i,t-63}} - 1
\]

### Reasons for Selection

1. It produced the highest mean IC among the tested feature-target combinations.
2. It achieved an ICIR of approximately 0.89.
3. Its Newey-West t-statistic was positive and statistically strong under the selected HAC convention.
4. Its quintile returns increased monotonically from the lowest to the highest group.
5. Its top-minus-bottom quintile spread was positive.
6. Its mean IC remained nearly unchanged after winsorization.

The final implementation uses the raw 63-day momentum score without adding additional features.

### Final Signal Interface

The final implementation is provided in `stock_signal.py`.

The function:

```python
signal(prices)
```

Accepts a DataFrame containing the required historical price columns and returns a DataFrame containing:

- `day`
- `stock_id`
- `score`

Higher scores indicate stronger historical 63-day price momentum.

The implementation calculates the score using historical closing prices and does not use future target values.

---

## 11. Stability, Limitations and Research Considerations

Although 63-day momentum demonstrated strong overall historical results, its performance was not consistent across every evaluation period.

For the 126-day target, its mean IC across the four consecutive blocks was:

| Evaluation Block | Mean IC |
|---|---:|
| Block 1 | 0.0697 |
| Block 2 | 0.0473 |
| Block 3 | 0.1062 |
| Block 4 | -0.0145 |

The negative mean IC in the final block is an important limitation. It suggests that the predictive relationship weakened and reversed during the last evaluation period.

Other considerations include:

- The analysis uses historical anonymized stock data.
- The 126-day forward-return observations overlap.
- The quintile returns are not cost-adjusted realised portfolio returns.
- Transaction costs, slippage, market impact, and liquidity constraints were not fully modelled.
- The analysis does not establish whether the signal will remain effective in future market conditions.
- Extreme price movements could not be independently verified against corporate actions or external market records.
- The selected signal is based on historical predictive performance and may be affected by sample-specific behaviour.

Further research should include out-of-sample testing, transaction-cost modelling, portfolio constraints, and additional validation across different market regimes.

---

## 12. Project Structure

```text
pluswealth_research/
│
├── data/
│   ├── data.parquet
│   ├── data_with_targets.parquet
│   └── features.parquet
│
├── src/
│   ├── targets.py
│   ├── features.py
│   ├── evaluate.py
│   ├── correlation.py
│   ├── newey_west.py
│   ├── quintile_analysis.py
│   ├── turnover_analysis.py
│   ├── ic_stability.py
│   ├── robustness_check.py
│   └── robustness_test.py
│
├── output/
│   ├── ic_results.csv
│   ├── average_daily_feature_correlations.csv
│   ├── newey_west_results.csv
│   ├── quintile_comparison.csv
│   ├── daily_turnover.csv
│   └── all_features_ic_stability.csv
│
├── report/
│
├── main.py
├── stock_signal.py
└── README.md
```

---

## 13. Installation and Execution

### Requirements

- Python 3
- pandas
- NumPy
- SciPy
- statsmodels
- pyarrow

The project uses a Python virtual environment for dependency isolation.

### Step 1: Navigate to the Project

```bash
cd pluswealth_research
```

### Step 2: Activate the Virtual Environment

```bash
source .venv-1/bin/activate
```

### Step 3: Run the Complete Research Pipeline

```bash
python main.py
```

The main execution script runs the target construction, feature engineering, predictive evaluation, correlation analysis, Newey-West testing, quintile analysis, turnover analysis, IC stability analysis, and robustness checks.

It then validates the final signal output.

### Step 4: Validate the Signal Independently

```bash
python -c "from stock_signal import signal; import pandas as pd; prices = pd.read_parquet('data/data.parquet'); result = signal(prices); print(result.head()); print(result.shape)"
```

---

## 14. Output Files

The pipeline generates intermediate datasets and research results.

| Output File | Purpose |
|---|---|
| `data_with_targets.parquet` | Historical data with forward-return targets |
| `features.parquet` | Dataset containing engineered features |
| `ic_results.csv` | Mean IC and ICIR results |
| `average_daily_feature_correlations.csv` | Average daily feature correlation matrix |
| `newey_west_results.csv` | HAC-adjusted statistical results |
| `quintile_comparison.csv` | Quintile returns and top-bottom spreads |
| `daily_turnover.csv` | Daily top-quintile membership turnover |
| `all_features_ic_stability.csv` | IC stability across evaluation blocks |

---

## 15. Conclusion

This research evaluated ten historical price- and volume-based features across five forward-return horizons using a daily cross-sectional framework.

Among the tested combinations, 63-day momentum against the 126-day forward-return target produced the strongest overall mean Information Coefficient, with supporting statistical evidence and a monotonic quintile-return relationship.

The robustness test showed that the observed mean IC was largely unchanged after winsorization. However, the negative IC in the final evaluation block highlights the importance of regime sensitivity and further out-of-sample validation.

The final deliverable is a reproducible research pipeline and a standalone signal function that ranks stocks using historical 63-day momentum.

**The findings are intended as quantitative research evidence, not as a claim of guaranteed investment performance.**