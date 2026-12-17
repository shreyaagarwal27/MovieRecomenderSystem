import streamlit as st
import os
import pickle
import pandas as pd
import requests
from huggingface_hub import hf_hub_download

@st.cache_data(ttl=86400)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": os.getenv("TMDB_API_KEY"),
        "language": "en-US"
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()
        poster_path = data.get('poster_path')

        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path

        return None

    except requests.exceptions.RequestException as e:
        print("TMDB API Error:", e)
        return None

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies=[]
    recommended_movies_posters=[]

    for i in movies_list:
        movie_id=movies.iloc[i[0]].movie_id
        #fetch poster from api

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies,recommended_movies_posters


@st.cache_data
def load_movies():
    return pickle.load(open('movie_list_dict.pkl', 'rb'))

movies_list = load_movies()
movies = pd.DataFrame(movies_list)
@st.cache_resource
def load_similarity():
    similarity_path = hf_hub_download(
        repo_id="Shreya005/Movie-Recommeder-System",
        filename="similarity.pkl"
    )
    return pickle.load(open(similarity_path, 'rb'))

similarity = load_similarity()

st.title('Movie Recommender System')
selected_movie_name = st.selectbox(
    "How would you like to be contacted?",
    movies['title'].values,
)
if st.button("Recommend"):
  names,posters= recommend(selected_movie_name)
  col1, col2, col3,col4,col5 = st.columns(5)

  with col1:
      st.text(names[0])
      st.image(posters[0])

  with col2:
      st.text(names[1])
      st.image(posters[1])

  with col3:
      st.text(names[2])
      st.image(posters[2])
  with col4:
      st.text(names[3])
      st.image(posters[3])
  with col5:
      st.text(names[4])
      st.image(posters[4])

