import pandas as pd


def calculate_brand_performance(df):
    required = {
        "date",
        "brand",
        "category",
        "sales_value",
        "units",
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    data = df.copy()
    data["date"] = pd.to_datetime(data["date"])
    data["sales_value"] = pd.to_numeric(
        data["sales_value"], errors="raise"
    )
    data["units"] = pd.to_numeric(
        data["units"], errors="raise"
    )

    result = (
        data.groupby("brand", as_index=False)
        .agg(
            revenue=("sales_value", "sum"),
            units=("units", "sum"),
        )
        .sort_values("revenue", ascending=False)
    )

    total = result["revenue"].sum()

    result["revenue_share_pct"] = (
        result["revenue"] / total * 100
        if total else 0
    )

    return result
