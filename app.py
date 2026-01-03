import pickle
import streamlit as st
import requests

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    data = requests.get(url).json()
    poster_path = data['poster_path']
    return "https://image.tmdb.org/t/p/w500/" + poster_path

import pickle
import streamlit as st

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    recommended_movie_names = []

    for i in distances[1:6]:
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names


st.header("🎬 Movie Recommender System (Offline Version)")

movies = pickle.load(open("model/movie_list.pkl","rb"))
similarity = pickle.load(open("model/similarity.pkl","rb"))

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Search a movie",
    movie_list
)

if st.button("Show Recommendation"):
    names = recommend(selected_movie)

    for name in names:
        st.write("👉", name)
