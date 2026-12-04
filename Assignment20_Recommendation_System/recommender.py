import re
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'tmdb_5000_movies.csv'

def clean_text(text):
    words = re.sub(r'[^a-z0-9\s]', ' ', str(text).lower()).split()
    return ' '.join(word for word in words if word not in ENGLISH_STOP_WORDS)

class MovieRecommender:
    def __init__(self, path=DATA):
        raw = pd.read_csv(path)
        print('Task 1: Raw shape:', raw.shape, '\nColumns:', raw.columns.tolist())
        print(raw.head().to_string(index=False, max_colwidth=80))
        print('Missing values:', raw[['title', 'overview']].isna().sum().to_dict())
        print('Text feature: overview')
        self.movies = raw[['title', 'overview']].dropna(subset=['title']).copy()
        self.movies['overview'] = self.movies['overview'].fillna('')
        self.movies['title'] = self.movies['title'].str.strip()
        self.movies = self.movies[self.movies['title'] != ''].drop_duplicates('title').reset_index(drop=True)
        self.movies['clean_text'] = self.movies['overview'].apply(clean_text)
        print('Task 2: Cleaned:', self.movies['clean_text'].head().tolist())
        self.vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), dtype=pd.Series(dtype='float32').dtype.type)
        self.vectors = self.vectorizer.fit_transform(self.movies['clean_text'])
        print('Task 3: TF-IDF shape:', self.vectors.shape)
        self.similarity = cosine_similarity(self.vectors)
        print('Task 4: Similarity matrix:', self.similarity.shape)
        self.indices = pd.Series(self.movies.index, index=self.movies['title'])

    def recommend(self, item_name, top_n=5):
        if item_name not in self.indices:
            return pd.DataFrame(columns=['title', 'similarity'])
        idx = self.indices[item_name]
        scores = pd.Series(self.similarity[idx]).drop(idx).sort_values(ascending=False, kind='stable')
        scores = scores[scores > 0].head(max(0, top_n))
        result = self.movies.loc[scores.index, ['title']].copy()
        result['similarity'] = scores.values.round(4)
        return result.reset_index(drop=True)

if __name__ == '__main__':
    import sys
    engine = MovieRecommender(sys.argv[1] if len(sys.argv) > 1 else DATA)
    for title in engine.movies['title'].head(3):
        print('\nTask 5:', title)
        result = engine.recommend(title)
        print(result.to_string(index=False))
        assert title not in result['title'].values
        assert len(result) <= 5
        assert result['similarity'].is_monotonic_decreasing
    assert engine.recommend('Unknown title test').empty
    print('All recommendation checks passed.')
