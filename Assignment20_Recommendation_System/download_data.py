from pathlib import Path
from urllib.request import urlopen
from io import BytesIO
from zipfile import ZipFile

root = Path(__file__).resolve().parent
path = root / 'tmdb_5000_movies.csv'
if not path.exists():
    url = 'https://www.kaggle.com/api/v1/datasets/download/tmdb/tmdb-movie-metadata'
    with urlopen(url, timeout=120) as response:
        with ZipFile(BytesIO(response.read())) as archive:
            path.write_bytes(archive.read('tmdb_5000_movies.csv'))
print('Dataset ready:', path)
