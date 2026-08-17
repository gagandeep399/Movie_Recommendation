# 🎬 CineMatch — Movie Recommendation System

A content-based **Movie Recommendation System** built with Python, Pandas,
Scikit-learn, and a beautiful **Streamlit** web app — powered by a
**10,000-movie dataset**.

Give it a movie you like, and it recommends similar movies using
**TF-IDF vectorization + Cosine Similarity** on genres, director, language
and plot description.

---

## ✨ Features

- 📊 **10,000-movie dataset** (generated programmatically — runs 100% offline, no API keys needed)
- 🤖 Content-based recommendation engine (TF-IDF + Cosine Similarity)
- 🔍 Search any movie and get top-N similar recommendations
- 🎭 Browse top-rated movies by genre
- 🎨 Clean, colorful Streamlit UI with genre badges and poster cards
- 📈 EDA script with genre & rating distribution charts

---

## 📁 Project Structure

```
movie-recommendation-system/
├── data/
│   ├── generate_data.py      # generates the 10k movie dataset
│   └── movies_dataset.csv    # the dataset itself
├── src/
│   └── recommender.py        # core recommendation engine
├── assets/                   # EDA chart outputs
├── app.py                    # Streamlit web app
├── eda.py                    # exploratory data analysis script
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone / download this repo
```bash
git clone <your-repo-url>
cd movie-recommendation-system
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. (Optional) Regenerate the dataset
The dataset is already included, but you can regenerate it anytime:
```bash
python data/generate_data.py
```

### 4. Run the web app
```bash
streamlit run app.py
```
This opens the app in your browser at `http://localhost:8501`.

### 5. Or use the recommender directly in Python
```python
from src.recommender import MovieRecommender

rec = MovieRecommender("data/movies_dataset.csv")
print(rec.recommend("The Silent City", top_n=5))
```

### 6. (Optional) Run EDA
```bash
python eda.py
```
Generates `assets/genre_distribution.png` and `assets/rating_distribution.png`.

---

## 🧠 How It Works

1. Each movie's **genres + director + language + description** are combined
   into a single text "soup".
2. `TfidfVectorizer` converts this text into numerical vectors.
3. `cosine_similarity` measures how close each movie is to every other movie.
4. For a selected movie, the top-N most similar movies are returned.

---

## 📤 Push to GitHub

```bash
git init
git add .
git commit -m "Add Movie Recommendation System project"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

---

## 🛠️ Tech Stack

- Python 3
- Pandas & NumPy
- Scikit-learn (TF-IDF, Cosine Similarity)
- Streamlit (UI)
- Matplotlib (EDA)

---

## 📌 Note on the Dataset

The dataset (`movies_dataset.csv`) is **synthetically generated** using
`data/generate_data.py` so this project works fully offline with no
external downloads or API keys — perfect for demos, learning, and
portfolio use. Swap it out for a real dataset (e.g. TMDB, IMDb) anytime by
keeping the same column structure.

---

## 📄 License

Free to use for learning and portfolio purposes.
