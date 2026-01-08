# Movie Recommender App

A content-based movie recommender system built with Python and Streamlit. This application suggests movies similar to a user's selection using machine learning techniques (Cosine Similarity).

## 📝 Description

The Movie Recommender App helps users discover new movies based on their current favorites. By analyzing metadata such as genres, keywords, cast, crew, and plot summaries from the TMDB 5000 Movie Dataset, the system identifies and recommends movies with similar content profiles.

## 🚀 Live Demo

**[https://movie-recommender-app-hk9zssrecgokfqokvtyv3b4hp.streamlit.app/](https://movie-recommender-app-hk9zssrecgokfqokvtyv3b4hp.streamlit.app/)**

> *Note: If the app is sleeping, it may take a minute to wake up.*

## ✨ Features

- **Interactive Selection:** Search and select movies from a comprehensive list.
- **Visual Recommendations:** Displays movie posters and titles for the top 5 recommended films.
- **Content-Based Filtering:** Uses natural language processing (Bag of Words) to find similarities between movies.
- **Real-time API Integration:** Fetches up-to-date movie posters using the TMDB API.

## 🛠️ Technologies Used

- **Frontend:** [Streamlit](https://streamlit.io/)
- **Language:** Python 3
- **Machine Learning:** Scikit-learn (CountVectorizer, Cosine Similarity)
- **Data Manipulation:** Pandas, NumPy
- **API:** [The Movie Database (TMDB) API](https://www.themoviedb.org/documentation/api)

## 📂 Project Structure

```text
Movie-Recommender-App/
├── .idea/                  # IDE configuration files
├── app.py                  # Main Streamlit application
├── movies.pkl              # Pre-processed dataframe containing movie tags
├── similarity.pkl          # Pre-computed similarity matrix
├── cinema_scout_logo.png   # App Logo
├── requirements.txt        # Python dependencies
├── setup.sh                # Setup script for deployment
├── Procfile                # Heroku deployment configuration
└── README.md               # Project documentation

