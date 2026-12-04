import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer, ENGLISH_STOP_WORDS

# Load the expanded Assignment 17 dataset. Prefer earlier cleaned text if supplied.
df = pd.read_csv('text_data.csv')
assert len(df) >= 20
if 'final_clean_text' not in df.columns:
    # Lightweight fallback within allowed libraries; not WordNet lemmatization.
    text = df['text'].fillna('').str.lower()
    text = text.str.replace(r'https?://\S+|www\.\S+|[\w.+-]+@[\w.-]+\.[a-z]{2,}|<[^>]*>', ' ', regex=True)
    text = text.str.replace(r'[^a-z\s]', ' ', regex=True)
    stop = ENGLISH_STOP_WORDS - {'no', 'not', 'nor'}
    df['final_clean_text'] = text.apply(lambda s: ' '.join(w for w in s.split() if w not in stop))
texts = df['final_clean_text'].fillna('').astype(str).str.lower().str.strip().tolist()
df.to_csv('cleaned_text.csv', index=False)
options = {'token_pattern': r'(?u)\b\w+\b'}

# Task 1: Manual binary sentence-word encoding
sample = texts[:5]
vocab = sorted(set(word for sentence in sample for word in sentence.split()))
manual = [[int(word in sentence.split()) for word in vocab] for sentence in sample]
print('Task 1 vocabulary:', vocab)
print(pd.DataFrame(manual, columns=vocab))

# Task 2: Scikit-learn binary encoding
binary = CountVectorizer(binary=True, **options)
encoded = binary.fit_transform(sample)
print('Task 2 vocabulary:', binary.get_feature_names_out())
print(pd.DataFrame(encoded.toarray(), columns=binary.get_feature_names_out()))
assert np.array_equal(manual, encoded.toarray())

# Task 3: Bag of Words
bow = CountVectorizer(**options)
counts = bow.fit_transform(texts)
words = bow.get_feature_names_out()
print('Task 3 vocabulary size:', len(words))
print(pd.DataFrame(counts[:5].toarray(), columns=words).to_string(index=False))

# Task 4: Word frequency
freq = pd.Series(np.asarray(counts.sum(axis=0)).ravel(), index=words).sort_values(ascending=False)
print('Task 4 top 10:', freq.head(10))
print('Least frequent:', freq[freq == freq.min()])
print('BoW counts repeated occurrences, ignoring word order.')
freq.to_csv('word_frequency.csv', header=['count'])

# Task 5: Unigrams, bigrams, trigrams
summary = []
for n in [1, 2, 3]:
    vec = CountVectorizer(ngram_range=(n,n), **options)
    matrix = vec.fit_transform(texts)
    summary.append([str(n), matrix.shape[1]])
    print('Task 5 n =', n, 'shape:', matrix.shape)
    print(pd.DataFrame(matrix[:3].toarray(), columns=vec.get_feature_names_out()).to_string(index=False))

# Task 6: Combined n-grams
combined = CountVectorizer(ngram_range=(1,2), **options)
combined_matrix = combined.fit_transform(texts)
summary.append(['1-2', combined_matrix.shape[1]])
print('Task 6 combined shape:', combined_matrix.shape)
print('Example phrase not good:', 'not good' in combined.vocabulary_)
print('Bigrams distinguish not good from good, retaining local word order.')
print(pd.DataFrame(summary, columns=['N-gram','Vocabulary size']))

# Task 7: TF-IDF
tfidf = TfidfVectorizer(**options)
weights = tfidf.fit_transform(texts)
print('Task 7 vocabulary:', tfidf.get_feature_names_out())
print('TF-IDF shape:', weights.shape)
pd.DataFrame(weights.toarray(), columns=tfidf.get_feature_names_out()).to_csv('tfidf_matrix.csv', index=False)

# Task 8: Compare frequency and TF-IDF on matching vocabulary
comparison = pd.DataFrame({'word': words, 'count': np.asarray(counts.sum(axis=0)).ravel(), 'document_frequency': np.asarray((counts > 0).sum(axis=0)).ravel(), 'idf': tfidf.idf_, 'mean_tfidf': np.asarray(weights.mean(axis=0)).ravel()})
print('Task 8 common words:', comparison.sort_values('count', ascending=False).head(10))
row = pd.Series(weights[0].toarray().ravel(), index=words)
positive = row[row > 0].sort_values(ascending=False)
print('High TF-IDF in first document:', positive.head(3))
print('Low nonzero TF-IDF in first document:', positive.tail(3))
print('Common words have lower IDF because they appear in more documents; normalization also affects weights.')
comparison.to_csv('bow_tfidf_comparison.csv', index=False)

# Task 9: Parameter exploration
for params in [{}, {'max_features': 10}, {'min_df': 2}, {'max_df': 0.2}]:
    vec = CountVectorizer(**options, **params)
    mat = vec.fit_transform(texts)
    print('Task 9', params, 'vocabulary size:', mat.shape[1])

# Task 10: Conceptual answers
# Binary encoding records presence; BoW records frequency.
# N-grams increase dimensions by adding distinct word sequences.
# Prefer TF-IDF when common words are less informative than distinctive words.
# Count-based vectors are sparse, miss semantic similarity and mostly lose order.
print('Task 10: See conceptual answers in code and Readme.md.')
