from pathlib import Path
import pandas as pd

#step1
def load_sales(path):
    """Read the CSV and add the revenue column."""
    df = pd.read_csv(path)
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df


def total_by_product(df):
    """Revenue per product, best first."""
    totals = df.groupby("product")["revenue"].sum()
    return totals.sort_values(ascending=False)

#step2
def best_seller(df):
    """Name of the product with the highest revenue."""
    return total_by_product(df).idxmax()


# Self-test: runs ONLY when you run this file directly
if __name__ == "__main__":
    demo = load_sales(Path(__file__).parent / "sales.csv")
    print("Self-test, best seller:", best_seller(demo))

