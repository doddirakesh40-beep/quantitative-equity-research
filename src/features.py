
import pandas as pd

# 1. Load dataset with target returns
df = pd.read_parquet("data/data_with_targets.parquet")

# 2. Sort stocks by stock ID and trading day
df = df.sort_values(["stock_id", "day"]).copy()

# 3. Calculate momentum features

# 5-day momentum
df["momentum_5"] = (
    df.groupby("stock_id")["close"].pct_change(5)
)

# 21-day momentum
df["momentum_21"] = (
    df.groupby("stock_id")["close"].pct_change(21)
)

# 63-day momentum
df["momentum_63"] = (
    df.groupby("stock_id")["close"].pct_change(63)
)

# 4. Display first 75 observations
print("\nMOMENTUM FEATURES")

print(
    df[[
        "stock_id",
        "day",
        "close",
        "momentum_5",
        "momentum_21",
        "momentum_63"
    ]].head(75)
)

# 5. Display summary statistics
print("\nMOMENTUM STATISTICS")

print(
    df[[
        "momentum_5",
        "momentum_21",
        "momentum_63"
    ]].describe()
)

# 6. Display missing values
print("\nMISSING VALUES")

print(
    df[[
        "momentum_5",
        "momentum_21",
        "momentum_63"
    ]].isnull().sum()
)

# 4. Calculate reversal features

# Calculate reversal features
df["reversal_1"] = -df.groupby("stock_id")["close"].pct_change(1)
df["reversal_5"] = -df.groupby("stock_id")["close"].pct_change(5)


# Calculate daily returns
df["daily_return"] = df.groupby("stock_id")["close"].pct_change()

# Calculate volatility features
df["volatility_21"] = (
    df.groupby("stock_id")["daily_return"]
    .transform(lambda x: x.rolling(21).std())
)

df["volatility_63"] = (
    df.groupby("stock_id")["daily_return"]
    .transform(lambda x: x.rolling(63).std())
)
# Calculate volume features

# 1. Average volume over 21 days
df["avg_volume_21"] = (
    df.groupby("stock_id")["volume"]
    .transform(lambda x: x.rolling(21).mean())
)

# 2. Volume ratio
df["volume_ratio_21"] = df["volume"] / df["avg_volume_21"]

# 3. Volume momentum over 5 days
df["volume_momentum_5"] = df.groupby("stock_id")["volume"].pct_change(5)

# 4. Volume volatility over 21 days
df["volume_volatility_21"] = (
    df.groupby("stock_id")["volume"]
    .transform(lambda x: x.pct_change().rolling(21).std())
)

# Display volume features
print("\nVOLUME FEATURES")
print(df[["stock_id", "day", "volume", "volume_ratio_21",
          "volume_momentum_5", "volume_volatility_21"]].head(75))

# Volume statistics
print("\nVOLUME STATISTICS")
print(df[["volume_ratio_21", "volume_momentum_5",
          "volume_volatility_21"]].describe())
# Display volatility features
print("\nVOLATILITY FEATURES")
print(df[["stock_id", "day", "daily_return", "volatility_21", "volatility_63"]].head(75))

# Volatility statistics
print("\nVOLATILITY STATISTICS")
print(df[["volatility_21", "volatility_63"]].describe())

# Save all calculated features
df.to_parquet("data/features.parquet", index=False)

print("\nAll features saved successfully!")
