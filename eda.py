"""
eda.py
------
Quick exploratory data analysis on the movie dataset.
Generates a couple of charts into the assets/ folder.

Run:
    python eda.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "data", "movies_dataset.csv")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)


def main():
    df = pd.read_csv(CSV_PATH)
    print(f"Loaded {len(df)} movies")
    print(df.describe(include="all").transpose().head(15))

    # Genre distribution
    genre_counts = df["genres"].str.split("|").explode().value_counts()
    plt.figure(figsize=(10, 6))
    genre_counts.plot(kind="bar", color="#457b9d")
    plt.title("Movie Count by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Number of Movies")
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, "genre_distribution.png"))
    plt.close()

    # Rating distribution
    plt.figure(figsize=(10, 6))
    df["rating"].plot(kind="hist", bins=30, color="#e63946")
    plt.title("Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(os.path.join(ASSETS_DIR, "rating_distribution.png"))
    plt.close()

    print(f"Charts saved to {ASSETS_DIR}/")


if __name__ == "__main__":
    main()
