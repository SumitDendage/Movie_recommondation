# Movie Recommender System

A **content-based** movie recommender built on the TMDB 5000 dataset. Pick a movie you like and get five similar titles with posters, served through a Streamlit web app.

<!-- live:start -->
[![CI](https://github.com/SumitDendage/Movie_recommondation/actions/workflows/ci.yml/badge.svg)](https://github.com/SumitDendage/Movie_recommondation/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Website:** pre-built in [`docs/`](docs/) and ready to publish, see [Deployment](#deployment).

![Screenshot of the website](docs/screenshot.jpg)
<!-- live:end -->

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-CountVectorizer%20%7C%20cosine%20similarity-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-web%20app-FF4B4B?logo=streamlit&logoColor=white)
![TMDB](https://img.shields.io/badge/TMDB-API-01B4E4?logo=themoviedatabase&logoColor=white)

## How it works

1. **Data** – merge `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` on title (≈4,800 movies).
2. **Feature engineering** – parse the JSON columns and keep genres, keywords, the top 3 cast members and the director; squash multi-word names (`Sam Worthington` → `SamWorthington`) so they act as single tokens.
3. **Tags** – combine overview + genres + keywords + cast + director into one "tags" text per movie.
4. **Vectorise** – `CountVectorizer(max_features=5000, stop_words="english")`.
5. **Similarity** – pairwise **cosine similarity** between all movie vectors.
6. **Recommend** – for the chosen movie, return the 5 most similar titles; the app fetches their posters from the TMDB API.

## Project structure

```text
├── notebook86c26b4f17.ipynb   # data preparation and model (Kaggle notebook)
├── app.py                     # Streamlit app
├── requirements.txt
└── model/                     # created by you: movie_list.pkl, similarity.pkl (git-ignored, ~180 MB)
```

## Run it

```bash
git clone https://github.com/SumitDendage/Movie_recommondation.git
cd Movie_recommondation
pip install -r requirements.txt
```

1. Run the notebook (on Kaggle with the [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata), or locally after downloading it). It writes `movie_list.pkl` and `similarity.pkl`; move both into a `model/` folder.
2. Get a free API key from [themoviedb.org](https://www.themoviedb.org/settings/api) for posters (optional — without it the app shows placeholders).
3. Start the app:

```bash
export TMDB_API_KEY=your_key      # Windows PowerShell: $env:TMDB_API_KEY="your_key"
streamlit run app.py
```

## Next steps

- TF-IDF or sentence embeddings instead of raw counts.
- Store only the top-N neighbours per movie instead of the full similarity matrix to cut the model from ~180 MB to a few MB.
- Blend with collaborative filtering from user ratings.

## Deployment

The website is pre-built as static files in [`docs/`](docs/), so it needs no build step:

- **GitHub Pages:** *Settings → Pages → Deploy from a branch → `main` / `/docs`*. It is then served at https://sumitdendage.github.io/Movie_recommondation/
- **Netlify or any static host:** import the repository; `netlify.toml` already points at `docs/`.

## Author

**Sumit Dendage** · [GitHub](https://github.com/SumitDendage) · [LinkedIn](https://www.linkedin.com/in/sumit-dendage-636a50201) · [Medium](https://dendagesumitbalkrishna123.medium.com)
