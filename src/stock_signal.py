import pandas as pd


def signal(prices: pd.DataFrame) -> pd.DataFrame:

    df = prices.copy()

    df = df.sort_values(["stock_id", "day"])

    df["score"] = (
        df.groupby("stock_id")["close"]
        .pct_change(periods=63)
    )

    result = df[["day", "stock_id", "score"]]

    result = result.dropna(subset=["score"])

    return result.reset_index(drop=True)