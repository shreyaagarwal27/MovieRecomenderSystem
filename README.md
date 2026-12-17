# 🎬 Movie Recommender System

A content-based Movie Recommendation System that suggests 5 similar movies based on the user's selected movie.

## 🚀 Live Demo
[Click here to try the application](https://movierecomendersystem.onrender.com)

## 🛠️ Tech Stack
- Python
- Streamlit
- Pandas
- Scikit-learn
- TMDB API
- Hugging Face Hub

## ✨ Features
- Search and select movies.
- Get 5 similar movie recommendations.
- Display movie posters using TMDB API.
- Interactive web interface built with Streamlit.

## ⚙️ Run Locally

1. Clone the repository:
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   cd YOUR_REPOSITORY_NAME
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set your TMDB API key as an environment variable:
   ```bash
   TMDB_API_KEY=your_api_key
   ```

4. Run the application:
   ```bash
   streamlit run app.py
   ```

## 📌 Model File
The similarity matrix (`similarity.pkl`) is hosted on Hugging Face Hub and downloaded automatically when the application runs.
