# Assignment 19: Word2Vec Text Embeddings

## Tasks 1–4: concepts
1. Word embeddings are dense learned numerical vectors. One-hot vectors give unrelated words equally distinct coordinates; BoW counts words without learning semantic similarity. Embeddings learn from shared contexts, so related words can have nearby vectors.
2. Word2Vec learns vectors by predicting words using local context. Vocabulary is the set of known words; context window is the maximum distance of neighboring words; embedding dimension is vector length (100 here).
3. CBOW predicts the center word from surrounding words: good ___ quality → product. Skip-Gram predicts surrounding words from product → good, quality. CBOW is usually faster and useful for frequent words and large corpora. Skip-Gram can represent rare words better, but often costs more computation. Both require sufficient examples.
4. Input uses word indices (conceptually one-hot). A hidden projection selects or averages embedding rows. Output scores predict target/context words, often using negative sampling. Training adjusts weights; the learned input weight rows become word embeddings.

Context/target → embedding projection → predicted target/context

## Tasks 5–8
Reuse the 20 cleaned illustrative review samples from Assignment 18 (not a new corpus). Train CBOW and Skip-Gram with vector_size=100, window=5, min_count=1, 100 epochs, seed=42, one worker. Compare elapsed time and neighbors; calculate cosine similarity and domain vector arithmetic. The famous king analogy cannot be evaluated because those words are absent. Domain analogies are illustrative, not expected to be accurate on such a tiny corpus.

## Task 9 (optional)
NumPy SVD computes two PCA coordinates per word. Exported as CSV; no graph is generated because plotting libraries are outside the stated restrictions. Clustering conclusions would be unreliable on this corpus.

## Task 10: observations
- CBOW aggregates context and tends to train faster; Skip-Gram predicts multiple neighbors and may learn rare words better. Actual timing varies; compare the printed outputs rather than assuming a winner.
- Word2Vec offers dense vectors and potential semantic similarity; TF-IDF provides interpretable document-specific importance.
- Word2Vec has a fixed vocabulary, static meanings, data sensitivity and weak representations with small corpora.
- Context matters because words can have different meanings in different sentences. Transformers produce context-dependent representations.

## Run
`python -m pip install -r requirements.txt`

`python assignment19.py`

Run from this folder. NLTK tokenizers used here require no resource downloads. The standard-library time module measures training time.
