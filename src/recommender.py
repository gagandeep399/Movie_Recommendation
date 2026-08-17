"""
recommender.py
---------------
Content-based Movie Recommendation Engine.

Combines genres, director, language and plot description into a single
"content soup" per movie, vectorizes it with TF-IDF, and recommends
similar movies using cosine similarity.

Usage:
    from src.recommender import MovieRecommender
    rec = MovieRecommender("data/movies_dataset.csv")
    rec.recommend("The Silent City", top_n=10)
"""

import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:
    def __init__(self, csv_path: str):
        if not os.path.exists(csv_path):
            raise FileNotFoundError(
                f"Dataset not found at '{csv_path}'. "
                f"Run `python data/generate_data.py` first."
            )

        self.df = pd.read_csv(csv_path)
        self.df["genres_clean"] = self.df["genres"].str.replace("|", " ", regex=False)
        self.df["soup"] = (
            self.df["genres_clean"] + " " +
            self.df["director"].fillna("") + " " +
            self.df["language"].fillna("") + " " +
            self.df["description"].fillna("")
        )

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df["soup"])

        # map lowercase title -> row index (keeps the first occurrence)
        self.title_to_index = pd.Series(
            self.df.index, index=self.df["title"].str.lower()
        ).drop_duplicates()

    def search(self, query: str, limit: int = 10):
        """Return titles that contain the query string (case-insensitive)."""
        mask = self.df["title"].str.lower().str.contains(query.lower())
        return self.df.loc[mask, "title"].head(limit).tolist()

    def recommend(self, title: str, top_n: int = 10) -> pd.DataFrame:
        """Return top_n movies most similar to the given title."""
        key = title.lower()
        if key not in self.title_to_index:
            raise ValueError(
                f"'{title}' not found in dataset. Use search() to find valid titles."
            )

        idx = self.title_to_index[key]
        # handle duplicate titles (same title, different index) -> take first
        if isinstance(idx, pd.Series):
            idx = idx.iloc[0]

        target_vector = self.tfidf_matrix[idx]
        sim_scores = cosine_similarity(target_vector, self.tfidf_matrix).flatten()

        similar_indices = sim_scores.argsort()[::-1]
        similar_indices = [i for i in similar_indices if i != idx][:top_n]

        result = self.df.loc[similar_indices, [
            "title", "year", "genres", "director", "rating", "language"
        ]].copy()
        result["similarity"] = sim_scores[similar_indices].round(3)
        return result.reset_index(drop=True)

    def recommend_by_genre(self, genre: str, top_n: int = 10) -> pd.DataFrame:
        """Return top rated movies within a given genre."""
        mask = self.df["genres"].str.contains(genre, case=False, na=False)
        subset = self.df.loc[mask].sort_values("rating", ascending=False)
        return subset[["title", "year", "genres", "rating", "language"]].head(top_n).reset_index(drop=True)


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, "data", "movies_dataset.csv")

    rec = MovieRecommender(csv_path)
    sample_title = rec.df.iloc[0]["title"]
    print(f"Recommendations for: {sample_title}\n")
    print(rec.recommend(sample_title, top_n=5))
