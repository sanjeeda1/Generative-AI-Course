import streamlit as st
from recommender import MovieRecommender, DATA

st.set_page_config(page_title='Movie Recommendation System', page_icon='🎬')
st.title('Movie Recommendation System')
st.write('Find similar movies using their descriptions, TF-IDF and cosine similarity.')

@st.cache_resource
def load_engine():
    return MovieRecommender()

if not DATA.exists():
    st.error('Dataset missing. Run download_data.py before starting the app.')
    st.stop()
engine = load_engine()
st.caption(f'{len(engine.movies):,} movies available')
movie = st.selectbox('Select a movie', sorted(engine.movies['title']))
if st.button('Generate Recommendations'):
    recommendations = engine.recommend(movie, 5)
    if recommendations.empty:
        st.info('No movies with matching text features were found.')
    else:
        st.success('Recommended movies')
        st.table(recommendations.rename(columns={'title': 'Movie', 'similarity': 'Cosine similarity'}))
