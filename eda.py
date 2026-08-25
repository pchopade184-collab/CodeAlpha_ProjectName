from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "books_dataset.csv"


def load_dataset():
    """Load the saved CSV dataset into a Pandas DataFrame."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}. Please run scraping.py first.")

    df = pd.read_csv(DATA_PATH)
    print("Dataset loaded successfully.")
    return df


def run_eda():
    """Show basic exploratory data analysis for the scraped dataset."""
    df = load_dataset()

    print("\nNumber of rows and columns:")
    print(df.shape)

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nColumn names and data types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    duplicate_count = df.duplicated().sum()
    print(f"\nDuplicate rows: {duplicate_count}")

    print("\nStatistical summary:")
    print(df.describe(include="all"))

    print("\nAverage price:")
    print(df["price_gbp"].mean())

    print("\nMinimum price:")
    print(df["price_gbp"].min())

    print("\nMaximum price:")
    print(df["price_gbp"].max())

    print("\nRating distribution:")
    print(df["rating"].value_counts().sort_index())

    print("\n5 most expensive books:")
    print(df.sort_values("price_gbp", ascending=False).head(5)[["title", "price_gbp"]])

    print("\n5 cheapest books:")
    print(df.sort_values("price_gbp", ascending=True).head(5)[["title", "price_gbp"]])


if __name__ == "__main__":
    print("Running Exploratory Data Analysis...")
    run_eda()
    print("EDA complete.")
