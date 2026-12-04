import pandas as pd
import numpy as np
from gensim.models import Word2Vec
from nltk.tokenize import TreebankWordTokenizer, PunktSentenceTokenizer
from time import perf_counter

# Tasks 1-4 and 10: see Readme.md
# Task 5: reuse the cleaned corpus from Assignment 18.
df = pd.read_csv('text_data.csv')
word_tokenizer = TreebankWordTokenizer()
sentence_tokenizer = PunktSentenceTokenizer()
sentences = [word_tokenizer.tokenize(s) for text in df['final_clean_text'].dropna() for s in sentence_tokenizer.tokenize(text) if s.strip()]
print('Task 5:', len(sentences), 'sentences:', sentences[:5])

# Tasks 6-7: identical settings for a fair illustrative comparison.
models = {}
for name, sg in [('CBOW', 0), ('Skip-Gram', 1)]:
    start = perf_counter()
    model = Word2Vec(sentences, vector_size=100, window=5, min_count=1,
                     sg=sg, workers=1, seed=42, epochs=100)
    elapsed = perf_counter() - start
    models[name] = model
    print(name, 'training seconds:', round(elapsed, 4))
    print('Vocabulary size:', len(model.wv))
    print('Product vector:', model.wv['product'])
    print('Similar words:', model.wv.most_similar('product', topn=5))
    assert model.wv['product'].shape == (100,)

# Task 8: similarity and vector arithmetic
wv = models['Skip-Gram'].wv
print('Similarity quality/good:', wv.similarity('quality', 'good'))
print('Similarity delivery/service:', wv.similarity('delivery', 'service'))
print('product - quality + service:', wv.most_similar(positive=['product', 'service'], negative=['quality'], topn=5))
if all(w in wv for w in ['king', 'man', 'woman']):
    print(wv.most_similar(positive=['king', 'woman'], negative=['man']))
else:
    print('King/man/woman analogy unavailable in this retail corpus; domain arithmetic shown above.')
print('Odd word out:', wv.doesnt_match(['product', 'quality', 'delivery', 'children']))
print('Vector norm:', np.linalg.norm(wv['product']))

# Task 9 (optional): PCA coordinates with NumPy; no plotting library allowed.
centered = wv.vectors - wv.vectors.mean(axis=0)
_, _, components = np.linalg.svd(centered, full_matrices=False)
xy = centered @ components[:2].T
pd.DataFrame({'word': wv.index_to_key, 'PC1': xy[:, 0], 'PC2': xy[:, 1]}).to_csv('embedding_coordinates.csv', index=False)
print('PCA coordinates exported; small corpus does not establish reliable semantic clusters.')
print('Task 10: See Readme.md.')
