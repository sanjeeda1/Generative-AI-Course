import re
import pandas as pd
import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import TreebankWordTokenizer, PunktSentenceTokenizer
from nltk.corpus import stopwords

# Task 1: inspect raw text
raw = pd.read_csv('text_data.csv')
df = raw.copy()
df['text'] = df['text'].fillna('').astype(str)
df['text_length'] = df['text'].str.len()
print(df[['text','text_length']].head())
print(df['text_length'].to_list())
for label, pattern in [('uppercase',r'[A-Z]'),('punctuation',r'[^\w\s]'),('numbers',r'\d'),('extra spaces',r'\s{2,}')]:
    print(label, df.text.str.contains(pattern).sum())
# Task 2: basic cleaning
def basic(text):
    return ' '.join(re.sub(r'[^a-z\s]', ' ', text.lower()).split())
df['clean_text_basic'] = df.text.apply(basic)
# Task 3: advanced cleaning (remove URLs, emails and HTML before punctuation)
def advanced(text):
    text = re.sub(r'https?://\S+|www\.\S+', ' ', text.lower())
    text = re.sub(r'\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b', ' ', text)
    text = re.sub(r'<[^>]*>', ' ', text)
    return basic(text)
df['clean_text_advanced'] = df.text.apply(advanced)
# Task 4: NLTK stopwords; preserve negation for sentiment-related text
for resource in ['stopwords','wordnet']:
    nltk.download(resource, quiet=True)
stop = set(stopwords.words('english')) - {'no','not','nor'}
def remove_stop(text):
    return ' '.join(word for word in text.split() if word not in stop)
df['text_no_stopwords'] = df.clean_text_advanced.apply(remove_stop)
# Task 5: optional slang and repeated characters; normalize before digits removed
slang = {'u':'you','gr8':'great'}
def normalize(text):
    text = re.sub(r'\b(?:u|gr8)\b', lambda m: slang[m.group()], text.lower())
    return re.sub(r'([a-z])\1{2,}', r'\1', text)
df['normalized_text'] = df.text.apply(normalize).apply(advanced)
# Task 6: sentence tokenization uses raw punctuation, words use cleaned text
word_tokenizer = TreebankWordTokenizer()
sentence_tokenizer = PunktSentenceTokenizer()
df['word_tokens'] = df.clean_text_advanced.apply(word_tokenizer.tokenize)
df['sentence_tokens'] = df.text.apply(sentence_tokenizer.tokenize)
print(df[['word_tokens','sentence_tokens']].head(3))
# Task 7 and 8: stemming and lemmatization
stemmer = PorterStemmer()
lemma = WordNetLemmatizer()
df['stemmed_text'] = df.word_tokens.apply(lambda words: ' '.join(stemmer.stem(w) for w in words))
df['lemmatized_text'] = df.word_tokens.apply(lambda words: ' '.join(lemma.lemmatize(w) for w in words))
print(df[['clean_text_advanced','stemmed_text','lemmatized_text']].head())
# Task 9: reusable pipeline
def nlp_preprocess(text):
    cleaned = advanced(text)
    filtered = remove_stop(cleaned)
    return ' '.join(lemma.lemmatize(w) for w in word_tokenizer.tokenize(filtered))
df['final_clean_text'] = df.text.apply(nlp_preprocess)
df.to_csv('processed_text.csv', index=False)
print(df[['text','final_clean_text']].head())
# Task 10: Basic cleaning removes punctuation and numbers; advanced cleaning
# removes structured noise first. Lemmatization retains dictionary words more
# often than stemming. Preprocessing reduces noisy vocabulary, but removing
# numbers or punctuation may lose useful context. WordNet defaults to nouns.
