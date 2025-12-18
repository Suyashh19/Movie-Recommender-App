import streamlit as st
import pickle
import pandas as pd
import requests


# ---------------- BACKEND ----------------
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=c41f5bef1c27c5d410d86eb1b4826563&language=en-US"
    try:
        response = requests.get(url)
        data = response.json()
        if 'poster_path' in data and data['poster_path'] is not None:
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
    except:
        pass
    return "https://via.placeholder.com/500x750?text=No+Poster"


def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:
        movie_id = movies_df.iloc[i[0]].movie_id
        recommended_movies.append(movies_df.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# ---------------- DATA LOAD ----------------
movies_df = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
movie_titles = movies_df['title'].values

# ---------------- UI CONFIGURATION ----------------
st.set_page_config(page_title="Cinema Scout", layout="wide", page_icon="🎬")

# Apply Logo (Official Streamlit Method)
try:
    st.logo("cinema_scout_logo.png", size="large")
except:
    pass  # Fallback if logo file is missing

# Custom CSS for "The World's Best UI" (Black/Powerful Theme)
st.markdown(
    """
    <style>
    /* Main Background: Pure Deep Black */
    .stApp {
        background: radial-gradient(circle at center, #111111 0%, #000000 100%);
        color: #ffffff;
    }

    /* Fixed Top-Left Logo Styling (In case st.logo is not enough) */
    .custom-logo {
        position: absolute;
        top: -50px;
        left: 10px;
        display: flex;
        align-items: center;
        gap: 10px;
        z-index: 1000;
    }

    /* Search Bar Design */
    .stSelectbox div[data-baseweb="select"] {
        background-color: #1a1a1a !important;
        border: 1px solid #333 !important;
        border-radius: 12px !important;
    }

    /* Button Design: Netflix Red */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #E50914 0%, #9B060C 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 10px;
        font-weight: bold;
        transition: 0.4s;
    }

    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(229, 9, 20, 0.6);
    }

    /* Movie Cards Glassmorphism */
    .movie-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 10px;
        text-align: center;
        transition: 0.3s ease;
    }

    .movie-card:hover {
        border-color: #E50914;
        background: rgba(255, 255, 255, 0.08);
    }

    /* Hide Streamlit Header/Footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True
)

# -------- HERO SECTION --------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    "<h1 style='text-align: center; font-size: 50px; font-weight: 900; letter-spacing: -1px; color: white;'>CINEMA <span style='color:#E50914;'>SCOUT</span></h1>",
    unsafe_allow_html=True)
st.markdown("<p style='text-align: center; opacity: 0.6;'>Experience the future of movie discovery.</p>",
            unsafe_allow_html=True)

# -------- CENTERED SEARCH BAR --------
# Logic: [Left Space, Search Bar, Right Space]
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    selected_movie_name = st.selectbox(
        "",
        movie_titles,
        index=None,
        placeholder="Search for a movie (e.g., Batman)..."
    )

    # Inner columns to center the button specifically
    b_col1, b_col2, b_col3 = st.columns([1, 1, 1])
    with b_col2:
        recommend_clicked = st.button("Recommend")

st.markdown("<br>", unsafe_allow_html=True)

# -------- RECOMMENDATIONS DISPLAY --------
if recommend_clicked:
    if selected_movie_name:
        with st.spinner("Curating your personalized list..."):
            names, posters = recommend(selected_movie_name)

        # 5 Columns for Posters
        cols = st.columns(5, gap="medium")
        for i in range(5):
            with cols[i]:
                st.markdown(f"""
                    <div class="movie-card">
                        <img src="{posters[i]}" style="width:100%; border-radius:10px; margin-bottom:10px;">
                        <p style="font-weight:600; font-size:14px; height:40px; overflow:hidden;">{names[i]}</p>
                    </div>
                """, unsafe_allow_html=True)
    else:
        st.warning("Please select a movie first!")

# -------- FOOTER --------
st.markdown("<br><br><br>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #444;'>Powered by TMDb API | Developed for Movie Enthusiasts</p>",
            unsafe_allow_html=True)