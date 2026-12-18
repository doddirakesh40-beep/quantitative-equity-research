
import pandas as pd

# Load dataset
df = pd.read_parquet("data/data.parquet")

# Rename volume column
df = df.rename(columns={"Volumne": "volume"})

# Sort data
df = df.sort_values(["stock_id", "day"]).copy()

# Calculate future returns
for horizon in [1, 5, 21, 63, 126]:

    future_close = (
        df.groupby("stock_id")["close"].shift(-(horizon + 1))
    )

    starting_close = (
        df.groupby("stock_id")["close"].shift(-1)
    )

    df[f"target_{horizon}d"] = (
        future_close / starting_close
    ) - 1

# Display target results
target_columns = [
    "target_1d",
    "target_5d",
    "target_21d",
    "target_63d",
    "target_126d"
]

print("TARGET RETURN SUMMARY")
print(df[target_columns].describe())

print("\nMissing target values:")
print(df[target_columns].isnull().sum())
# Save dataset with target columns
df.to_parquet("data/data_with_targets.parquet", index=False)

print("\nTarget dataset saved successfully!")