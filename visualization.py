from pathlib import Path

import matplotlib
import pandas as pd
import seaborn as sns

matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA_PATH = Path(__file__).resolve().parent / "data" / "books_dataset.csv"
CHARTS_FOLDER = Path(__file__).resolve().parent / "charts"
CHARTS_FOLDER.mkdir(exist_ok=True)


def load_dataset():
    """Load the scraped dataset."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}. Please run scraping.py first.")
    return pd.read_csv(DATA_PATH)


def plot_rating_distribution(df):
    """Create a bar chart for book rating counts."""
    plt.figure(figsize=(8, 6))
    sns.countplot(data=df, x="rating", palette="viridis")
    plt.title("Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(CHARTS_FOLDER / "rating_distribution.png")
    plt.close()


def plot_price_distribution(df):
    """Create a histogram for book prices."""
    plt.figure(figsize=(8, 6))
    sns.histplot(df["price_gbp"], bins=15, kde=True, color="steelblue")
    plt.title("Price Distribution")
    plt.xlabel("Price (GBP)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(CHARTS_FOLDER / "price_distribution.png")
    plt.close()


def plot_price_vs_rating(df):
    """Create a scatter plot of price against rating."""
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=df, x="rating", y="price_gbp", color="darkorange")
    plt.title("Price vs Rating")
    plt.xlabel("Rating")
    plt.ylabel("Price (GBP)")
    plt.tight_layout()
    plt.savefig(CHARTS_FOLDER / "price_vs_rating.png")
    plt.close()


def plot_top_10_expensive(df):
    """Create a bar chart of the top 10 most expensive books."""
    top_books = df.sort_values("price_gbp", ascending=False).head(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top_books, x="price_gbp", y="title", palette="magma")
    plt.title("Top 10 Expensive Books")
    plt.xlabel("Price (GBP)")
    plt.ylabel("Book Title")
    plt.tight_layout()
    plt.savefig(CHARTS_FOLDER / "top_10_expensive.png")
    plt.close()


def plot_average_price_by_rating(df):
    """Create a bar chart showing average price for each rating."""
    avg_price = df.groupby("rating")["price_gbp"].mean().reset_index()
    plt.figure(figsize=(8, 6))
    sns.barplot(data=avg_price, x="rating", y="price_gbp", palette="Set2")
    plt.title("Average Price by Rating")
    plt.xlabel("Rating")
    plt.ylabel("Average Price (GBP)")
    plt.tight_layout()
    plt.savefig(CHARTS_FOLDER / "average_price_by_rating.png")
    plt.close()


def run_visualization():
    """Generate all required charts from the dataset."""
    df = load_dataset()

    plot_rating_distribution(df)
    plot_price_distribution(df)
    plot_price_vs_rating(df)
    plot_top_10_expensive(df)
    plot_average_price_by_rating(df)

    print("Charts saved in the charts folder.")
    for chart_name in [
        "rating_distribution.png",
        "price_distribution.png",
        "price_vs_rating.png",
        "top_10_expensive.png",
        "average_price_by_rating.png",
    ]:
        print(f"- {CHARTS_FOLDER / chart_name}")


if __name__ == "__main__":
    print("Generating charts...")
    run_visualization()
    print("Visualization complete.")
