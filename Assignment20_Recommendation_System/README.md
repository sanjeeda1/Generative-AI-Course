# Assignment 20 — Movie Recommendation System

Dataset: [TMDB 5000 Movie Dataset (Kaggle)](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata). Use tmdb_5000_movies.csv, with title as identifier and overview as text feature. The original dataset is not bundled because the download could not be accessed in this environment. The included test_movies.csv is synthetic and only for testing, not a substitute for the required dataset.

## Tasks 1–5
Load CSV, inspect shape/columns/head/missing values, fill missing descriptions, lowercase, remove punctuation and English stopwords, and store clean_text. TF-IDF uses up to 10,000 unigram/bigram features. Cosine similarity measures vector direction rather than raw magnitude; a larger score indicates more shared weighted terms, not probability of liking a movie. The all-items similarity matrix is stored in memory using float32. The recommend method excludes the selected movie and returns up to five positive matches sorted by score.

## Tasks 6–7: run locally
```sh
python -m pip install -r requirements.txt
python download_data.py
python recommender.py
python -m streamlit run app.py
```
If automatic download fails, manually download and extract the named CSV from Kaggle into this folder. For offline synthetic checks: `python recommender.py test_movies.csv`.

## Tasks 8–9: Render deployment
Create a Web Service at https://dashboard.render.com, connect GitHub, choose sanjeeda1/Generative-AI-Course, branch main, root directory Assignment20_Recommendation_System, Python runtime. Select an appropriate instance (free if offered). Build command: `pip install -r requirements.txt && python download_data.py`. Start command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true`. Health check path: `/_stcore/health`. If Kaggle download fails, provide the original CSV in the project folder where permitted. After deploy, open the assigned HTTPS URL, test at least three movies, ensure the selected title is excluded and recommendations are sorted, and submit the URL. Deployment and live validation are pending; no live URL has been created.
