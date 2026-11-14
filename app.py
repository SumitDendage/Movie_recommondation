"""Streamlit front end for the content-based movie recommender.

Run the notebook first to create model/movie_list.pkl and model/similarity.pkl,
then: streamlit run app.py
"""
import os
import pickle

import requests
import streamlit as st

TMDB_API_KEY = os.getenv("TMDB_API_KEY", "")
PLACEHOLDER = "https://via.placeholder.com/500x750?text=No+poster"


@st.cache_resource
def load_model():
    with open("model/movie_list.pkl", "rb") as f:
        movies = pickle.load(f)
    with open("model/similarity.pkl", "rb") as f:
        similarity = pickle.load(f)
    return movies, similarity


@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    """Poster URL from The Movie Database (TMDB), or a placeholder."""
    if not TMDB_API_KEY:
        return PLACEHOLDER
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}"
        data = requests.get(url, params={"api_key": TMDB_API_KEY, "language": "en-US"}, timeout=10).json()
        path = data.get("poster_path")
        return f"https://image.tmdb.org/t/p/w500/{path}" if path else PLACEHOLDER
    except requests.RequestException:
        return PLACEHOLDER


def recommend(movie, movies, similarity, n=5):
    index = movies[movies["title"] == movie].index[0]
    ranked = sorted(enumerate(similarity[index]), reverse=True, key=lambda x: x[1])[1:n + 1]
    names, posters = [], []
    for i, _ in ranked:
        row = movies.iloc[i]
        names.append(row.title)
        posters.append(fetch_poster(row.movie_id))
    return names, posters


st.header("Movie Recommender System")
movies, similarity = load_model()

selected_movie = st.selectbox("Type or select a movie from the dropdown", movies["title"].values)

if st.button("Show Recommendation"):
    names, posters = recommend(selected_movie, movies, similarity)
    for col, name, poster in zip(st.columns(len(names)), names, posters):
        with col:
            st.text(name)
            st.image(poster)
