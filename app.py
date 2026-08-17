"""
app.py
------
Streamlit UI for the Movie Recommendation System.

Run:
    streamlit run app.py
"""

import os
import random
import streamlit as st
from src.recommender import MovieRecommender

# ---------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------
st.set_page_config(
    page_title="CineMatch — Movie Recommender",
    page_icon="🎬",
    layout="wide",
)

CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "movies_dataset.csv")

GENRE_COLORS = {
    "Action": "#e63946", "Adventure": "#f4a261", "Comedy": "#ffca3a",
    "Crime": "#6d6875", "Drama": "#457b9d", "Fantasy": "#9d4edd",
    "Horror": "#1d1d1d", "Mystery": "#5f0f40", "Romance": "#ff5d8f",
    "Sci-Fi": "#00b4d8", "Thriller": "#8d0801", "War": "#525252",
    "Animation": "#43aa8b", "Family": "#90be6d", "Musical": "#f9844a",
    "Biography": "#277da1", "History": "#4d908e", "Sport": "#f3722c",
}


def genre_badges(genre_string: str) -> str:
    genres = genre_string.split("|")
    badges = ""
    for g in genres:
        color = GENRE_COLORS.get(g, "#333333")
        badges += (
            f'<span style="background:{color};color:white;padding:3px 10px;'
            f'border-radius:12px;font-size:12px;margin-right:6px;'
            f'display:inline-block;margin-bottom:4px;">{g}</span>'
        )
    return badges


def poster_placeholder(title: str, genre_string: str) -> str:
    """Generates a CSS gradient 'poster' card since no real images are used."""
    first_genre = genre_string.split("|")[0]
    color = GENRE_COLORS.get(first_genre, "#333333")
    initials = "".join([w[0] for w in title.split()[:2]]).upper()
    return f"""
    <div style="
        background: linear-gradient(135deg, {color} 0%, #111 100%);
        border-radius: 14px;
        height: 170px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 42px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 10px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.25);
    ">{initials}</div>
    """


@st.cache_resource
def load_recommender():
    return MovieRecommender(CSV_PATH)


def stars(rating: float) -> str:
    full = int(round(rating / 2))
    return "⭐" * max(full, 1) + f"  {rating}/10"


# ---------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------
st.sidebar.title("🎬 CineMatch")
st.sidebar.caption("Content-based Movie Recommendation Engine")
st.sidebar.markdown("---")

try:
    rec = load_recommender()
except FileNotFoundError as e:
    st.error(str(e))
    st.stop()

mode = st.sidebar.radio("Explore by", ["🔍 Search a movie", "🎭 Browse by genre"])
st.sidebar.markdown("---")
st.sidebar.metric("Movies in database", f"{len(rec.df):,}")
st.sidebar.metric("Genres available", len(GENRE_COLORS))

# ---------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------
st.markdown(
    """
    <h1 style="margin-bottom:0;">🎬 CineMatch</h1>
    <p style="color:gray;margin-top:0;">Discover your next favorite movie — powered by TF-IDF + Cosine Similarity</p>
    """,
    unsafe_allow_html=True,
)
st.markdown("---")

# ---------------------------------------------------------------------
# Search mode
# ---------------------------------------------------------------------
if mode == "🔍 Search a movie":
    col1, col2 = st.columns([3, 1])
    with col1:
        query = st.text_input("Type a movie title", placeholder="e.g. Silent City")
    with col2:
        top_n = st.slider("Recommendations", 5, 20, 10)

    if query:
        matches = rec.search(query, limit=15)
        if not matches:
            st.warning("No matching movie found. Try another keyword.")
        else:
            selected = st.selectbox("Select a movie", matches)

            if selected:
                movie_row = rec.df[rec.df["title"] == selected].iloc[0]

                st.markdown("### Selected Movie")
                c1, c2 = st.columns([1, 3])
                with c1:
                    st.markdown(poster_placeholder(selected, movie_row["genres"]), unsafe_allow_html=True)
                with c2:
                    st.subheader(selected)
                    st.markdown(genre_badges(movie_row["genres"]), unsafe_allow_html=True)
                    st.write(f"**Year:** {movie_row['year']} &nbsp;|&nbsp; **Language:** {movie_row['language']} &nbsp;|&nbsp; **Runtime:** {movie_row['runtime_minutes']} min", unsafe_allow_html=True)
                    st.write(stars(movie_row["rating"]))
                    st.caption(movie_row["description"])

                st.markdown("---")
                st.markdown(f"### Because you liked *{selected}*")

                results = rec.recommend(selected, top_n=top_n)
                cols = st.columns(5)
                for i, row in results.iterrows():
                    with cols[i % 5]:
                        st.markdown(poster_placeholder(row["title"], row["genres"]), unsafe_allow_html=True)
                        st.markdown(f"**{row['title']}**")
                        st.markdown(genre_badges(row["genres"]), unsafe_allow_html=True)
                        st.caption(f"{row['year']} · {row['language']}")
                        st.progress(min(max(row["similarity"], 0.0), 1.0), text=f"Match: {row['similarity']*100:.0f}%")
    else:
        st.info("👆 Start typing a movie title to get personalized recommendations.")

# ---------------------------------------------------------------------
# Genre browse mode
# ---------------------------------------------------------------------
else:
    genre = st.selectbox("Choose a genre", sorted(GENRE_COLORS.keys()))
    top_n = st.slider("How many movies", 5, 30, 12)

    st.markdown(f"### Top rated {genre} movies")
    results = rec.recommend_by_genre(genre, top_n=top_n)

    cols = st.columns(4)
    for i, row in results.iterrows():
        with cols[i % 4]:
            st.markdown(poster_placeholder(row["title"], row["genres"]), unsafe_allow_html=True)
            st.markdown(f"**{row['title']}**")
            st.markdown(genre_badges(row["genres"]), unsafe_allow_html=True)
            st.caption(f"{row['year']} · {row['language']}")
            st.write(stars(row["rating"]))

st.markdown("---")
st.caption("Built with ❤️ using Python, Pandas, Scikit-learn & Streamlit — for learning & portfolio purposes.")
