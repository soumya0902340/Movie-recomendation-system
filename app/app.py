import streamlit as st
import pickle

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Cinema Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
movies = pickle.load(open('../models/movie_list.pkl', 'rb'))
similarity = pickle.load(open('../models/similarity.pkl', 'rb'))

# ---------------- POSTER FUNCTION (SAFE + STABLE) ----------------
def fetch_poster(name):
    name = name.replace(" ", "+")
    return f"https://dummyimage.com/300x450/000/ffffff&text={name}"

# ---------------- RECOMMEND FUNCTION ----------------
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = similarity[index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:9]

    recommended_movies = []
    recommended_posters = []

    for i in movie_list:
        title = movies.iloc[i[0]].title
        recommended_movies.append(title)
        recommended_posters.append(fetch_poster(title))

    return recommended_movies, recommended_posters

# ---------------- CSS (CINEMA STYLE UI) ----------------
st.markdown("""
<style>

body {
    background-color: #0e1117;
    color: white;
}

h1, h2, h3 {
    color: #E50914;
    text-align: center;
}

.movie-title {
    text-align: center;
    font-size: 14px;
    font-weight: bold;
    margin-top: 8px;
    color: white;
}

img {
    border-radius: 12px;
    box-shadow: 0px 5px 20px rgba(0,0,0,0.6);
    transition: 0.3s;
}

img:hover {
    transform: scale(1.05);
    cursor: pointer;
}

.stButton>button {
    width: 100%;
    height: 50px;
    background-color: #E50914;
    color: white;
    border-radius: 10px;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎬 Cinema AI")
menu = st.sidebar.radio("Navigation", ["Home", "Recommend", "About"])

# ---------------- HOME ----------------
if menu == "Home":
    st.title("🎬 Cinema Movie Recommender System")

    st.markdown("### 🍿 Discover movies like a streaming platform")

    st.image(
        "https://images.unsplash.com/photo-1524985069026-dd778a71c7b4",
        use_container_width=True
    )

    st.markdown("""
    ### ✨ Features
    - AI-based recommendations  
    - Cinema-style grid UI  
    - Fast and lightweight  
    - No API required  
    """)

# ---------------- RECOMMEND ----------------
elif menu == "Recommend":

    st.title("🎥 Find Your Next Movie")

    selected_movie = st.selectbox(
        "Search Movie",
        movies['title'].values
    )

    if st.button("🔥 Get Recommendations"):

        names, posters = recommend(selected_movie)

        st.markdown("## 🎯 Recommended For You")

        cols = st.columns(4)

        for i in range(len(names)):
            with cols[i % 4]:
                st.image(posters[i], use_container_width=True)
                st.markdown(
                    f"<div class='movie-title'>{names[i]}</div>",
                    unsafe_allow_html=True
                )

# ---------------- ABOUT ----------------
elif menu == "About":

    st.title("📌 About This Project")

    st.markdown("""
    This is a **Cinema-Style Movie Recommendation System** built using:

    - Content-Based Filtering
    - Cosine Similarity (ML)
    - Streamlit UI
    - Python Data Science Stack

    ### 🚀 Key Improvements:
    - Fully working poster system (no API)
    - Cinema-style grid layout
    - Clean modern UI
    - Fast performance
    """)
