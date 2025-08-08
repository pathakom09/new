import pickle
import streamlit as st
import requests
import pandas as pd
import os
import gdown

# ==============================
# Function to fetch movie poster
# ==============================
@st.cache_data
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    data = requests.get(url).json()
    poster_path = data.get('poster_path', "")
    full_path = f"https://image.tmdb.org/t/p/w500/{poster_path}" if poster_path else ""
    return full_path

# ==============================
# Recommendation Function
# ==============================
@st.cache_data
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:21]:
        movie_id = movies.iloc[i[0]].id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names, recommended_movie_posters

# ==============================
# Load pickle files (relative paths)
# ==============================
BASE_DIR = os.path.dirname(__file__)
movies_dictPath = os.path.join(BASE_DIR, "movies_dict.pkl")
similarityPath = os.path.join(BASE_DIR, "similarity.pkl")
with open(movies_dictPath, 'rb') as f:
    movies_dict = pickle.load(f)

# Download similarity.pkl from Google Drive if not present
if not os.path.exists(similarityPath):
    file_id = "1axfQYwDo_8DZ5_Q_NMH8UfoalgY34WG2"
    url = f"https://drive.google.com/uc?id={file_id}"
    gdown.download(url, similarityPath, quiet=False)

# Load similarity
with open(similarityPath, 'rb') as f:
    similarity = pickle.load(f)
movies = pd.DataFrame(movies_dict)

# ==============================
# Streamlit UI
# ==============================
st.header('Movie Recommender System')

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie)

    num_columns = 5
    num_rows = 5

    for row in range(num_rows):
        cols = st.columns(num_columns)
        for col_idx, col in enumerate(cols):
            movie_idx = row * num_columns + col_idx
            if movie_idx < len(recommended_movie_names):
                with col:
                    st.write(recommended_movie_names[movie_idx])
                    st.image(recommended_movie_posters[movie_idx])
                    url = 'https://movie-web.app/search/movie'
                    st.markdown(f"[Watch Here]({url})", unsafe_allow_html=True)
