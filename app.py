import pickle
import streamlit as st
import requests
import pandas as pd
import webbrowser
@st.cache_data
def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
    data = requests.get(url)
    data = data.json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    return full_path
@st.cache_data
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:21]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters
    #return recommended_movie_names



st.header('Movie Recommender')
movies_dictPath="C:\\Users\\ompat\\Downloads\\movie recomendation (2)\\movie recomendation\\movies_dict.pkl"
similarityPath="C:\\Users\\ompat\\Downloads\\movie recomendation (2)\\movie recomendation\\similarity.pkl"
movies_dict = pickle.load(open(movies_dictPath,'rb'))
similarity = pickle.load(open(similarityPath,'rb'))
movies=pd.DataFrame(movies_dict)

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names,recommended_movie_posters = recommend(selected_movie)
    #recommended_movie_names = recommend(selected_movie)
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
                            st.markdown(url)


