# Assignment 18: Text Vectorization Techniques

All ten tasks are in assignment18.py. The original eight illustrative Assignment 17 samples are retained and twelve original samples added to meet the 20-sample requirement. Assignment 17 itself is unchanged. Its final_clean_text output was not available, so this script uses lightweight cleaning with Pandas and scikit-learn stopwords (retaining negation), not WordNet lemmatization. If a final_clean_text column is provided, it is reused. No classifier or model training is performed.

## Run
From this folder: `python -m pip install -r requirements.txt` then `python assignment18.py`.

## Conceptual answers
1. Binary sentence-level encoding records presence (0/1); BoW records occurrence counts.
2. N-grams add distinct word sequences, increasing potential feature dimensionality.
3. TF-IDF is useful when terms appearing across many documents are less informative than distinctive terms.
4. Count-based vectors can be sparse, do not understand synonyms or meaning, and lose order beyond their n-gram window.

Outputs: cleaned_text.csv, word_frequency.csv, tfidf_matrix.csv, bow_tfidf_comparison.csv.
