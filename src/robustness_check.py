
import pandas as pd

df = pd.read_parquet("data/features.parquet")

feature = "momentum_63"

print("\nMOMENTUM 63 EXTREME VALUE CHECK")
print("--------------------------------")

print("\nBasic statistics:")
print(df[feature].describe(
    percentiles=[0.01, 0.05, 0.50, 0.95, 0.99]
))

print("\nLowest 10 values:")
print(df.nsmallest(10, feature)[["day", "stock_id", feature]])
print("\nHighest 10 values:")
print(df.nlargest(10, feature)[["day", "stock_id", feature]])

# Count unusually large positive and negative values
print("\nExtreme value counts:")
print("Below -50%:", (df[feature] < -0.50).sum())
print("Above +100%:", (df[feature] > 1.00).sum())
print("Above +200%:", (df[feature] > 2.00).sum())

print("\nRAW PRICE CHECK FOR S0478")

stock = df[df["stock_id"] == "S0478"].copy()

stock = stock[
    (stock["day"] >= 60) &
    (stock["day"] <= 70)
]

print(
    stock[["day", "stock_id", "close", "momentum_63"]]
    .to_string(index=False)
)
stock = df[df["stock_id"] == "S0478"].sort_values("day")

check = stock[stock["day"].isin([1, 64])]

print(check[["day", "close", "momentum_63"]])

day1_close = stock.loc[stock["day"] == 1, "close"].iloc[0]
day64_close = stock.loc[stock["day"] == 64, "close"].iloc[0]

manual_momentum = (day64_close / day1_close) - 1

print("Manual momentum:", manual_momentum)
print("\nEXTREME MOMENTUM BY STOCK")
print("--------------------------")

extreme = df[df["momentum_63"] > 1]

print("Number of extreme observations:", len(extreme))
print("Number of unique stocks:", extreme["stock_id"].nunique())

print("\nTop 10 stocks with most extreme observations:")

print(
    extreme.groupby("stock_id")
    .size()
    .sort_values(ascending=False)
    .head(10)
)
print("\nRAW PRICE CHECK FOR S0785")
print("-------------------------")

stock = df[df["stock_id"] == "S0785"].sort_values("day")

extreme_days = stock[stock["momentum_63"] > 1]["day"].head(5)

print(
    stock[stock["day"].isin(extreme_days)]
    [["day", "close", "momentum_63"]]
)

print("\nPrevious 63-day prices:")

for day in extreme_days:
    previous_day = day - 63

    print(
        stock[stock["day"].isin([previous_day, day])]
        [["day", "close"]]
    )