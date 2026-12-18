
import pandas as pd


def signal(prices: pd.DataFrame) -> pd.DataFrame:

    required_columns = {"day", "stock_id", "close"}

    if not required_columns.issubset(prices.columns):
        raise ValueError("Input data must contain day, stock_id and close")

    df = prices.copy()

    df = df.sort_values(["stock_id", "day"])

    # Calculate 63-day momentum
    df["score"] = (
        df.groupby("stock_id")["close"]
        .pct_change(periods=63)
    )

    # Return only the required columns
    result = df[["day", "stock_id", "score"]].copy()

    # Remove rows without enough historical data
    result = result.dropna(subset=["score"])

    return result.reset_index(drop=True)
