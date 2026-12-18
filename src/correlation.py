
import pandas as pd
import os

df = pd.read_parquet("data/features.parquet")

os.makedirs("output", exist_ok=True)

features = [
    "momentum_5",
    "momentum_21",
    "momentum_63",
    "reversal_1",
    "reversal_5",
    "volatility_21",
    "volatility_63",
    "volume_ratio_21",
    "volume_momentum_5",
    "volume_volatility_21"
]

daily_correlations = []

for day, group in df.groupby("day"):

    valid = group[features].dropna()

    if len(valid) < 10:
        continue

    correlation = valid.corr(method="spearman")

    daily_correlations.append(correlation)

# Average the daily correlation matrices
average_correlation = pd.concat(
    daily_correlations,
    keys=range(len(daily_correlations))
).groupby(level=1).mean()

print("\nAVERAGE DAILY SPEARMAN CORRELATION")
print("----------------------------------")
print(average_correlation.round(3).to_string())

print("\nNumber of trading days:", len(daily_correlations))

average_correlation.to_csv(
    "output/average_daily_feature_correlations.csv"
)

print("\nCorrected correlation matrix saved successfully!")
