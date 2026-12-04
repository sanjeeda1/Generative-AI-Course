"""Assignment 22: Embeddings, Vector Stores and Similarity Search."""
import argparse
import os
import time
import math
from pathlib import Path
from getpass import getpass
from langchain_community.document_loaders import TextLoader, CSVLoader, PyPDFLoader, WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.vectorstores import FAISS
from langchain_chroma import Chroma

ROOT = Path(__file__).resolve().parent
URL = 'https://example.com/'  # same website as Assignment 21
QUERIES = ['What products are available?', 'What does the company guide explain?', 'What is the purpose of Example Domain?']


def load_chunks(offline=False):
    data = ROOT / 'data'
    docs = TextLoader(str(data / 'notes.txt'), encoding='utf-8').load()
    docs += CSVLoader(str(data / 'products.csv'), encoding='utf-8').load()
    docs += PyPDFLoader(str(data / 'company_guide.pdf')).load()
    if not offline:
        docs += WebBaseLoader(URL, requests_kwargs={'timeout': 20}).load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=40)
    chunks = [d for d in splitter.split_documents(docs) if d.page_content.strip()]
    print('Documents:', len(docs), 'Chunks:', len(chunks))
    return chunks


def embedding_model(backend):
    if backend == 'openai':
        from langchain_openai import OpenAIEmbeddings
        if not os.getenv('OPENAI_API_KEY'):
            os.environ['OPENAI_API_KEY'] = getpass('OpenAI API key: ')
        return OpenAIEmbeddings(model='text-embedding-3-small')
    if backend == 'huggingface':
        from langchain_huggingface import HuggingFaceEmbeddings
        return HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2', encode_kwargs={'normalize_embeddings': True})
    from langchain_ollama import OllamaEmbeddings
    return OllamaEmbeddings(model='nomic-embed-text')


def measure(model, chunks, name):
    start = time.perf_counter()
    vectors = model.embed_documents([d.page_content for d in chunks])
    elapsed = time.perf_counter() - start
    print(name, 'dimension:', len(vectors[0]), 'seconds:', round(elapsed, 3))
    print('Sample values:', vectors[0][:8])
    return vectors, elapsed


def cosine(a, b):
    denominator = math.sqrt(sum(x*x for x in a) * sum(y*y for y in b))
    return sum(x*y for x, y in zip(a, b)) / denominator if denominator else 0.0


def show(results):
    for i, doc in enumerate(results, 1):
        print(f'{i}. {doc.page_content}\nSource: {doc.metadata.get("source", "unknown")}')


# Task 4: core similarity search, with precomputed document embeddings.
def make_search(model, chunks, vectors):
    def search(query, top_k=3):
        query_vector = model.embed_query(query)
        ranked = sorted(range(len(vectors)), key=lambda i: cosine(query_vector, vectors[i]), reverse=True)
        return [chunks[i] for i in ranked[:max(0, top_k)]]
    return search


# Tasks 7, 8, 10: separate storage per embedding model.
def build_store(chunks, model, backend, store_type):
    if store_type == 'faiss':
        store = FAISS.from_documents(chunks, model, normalize_L2=True)
        path = ROOT / 'vectorstores' / ('faiss_' + backend)
        store.save_local(str(path))
        # Only reload the trusted index just created by this program.
        return FAISS.load_local(str(path), model, allow_dangerous_deserialization=True, normalize_L2=True)
    path = ROOT / 'vectorstores' / ('chroma_' + backend)
    store = Chroma(collection_name='knowledge', embedding_function=model, persist_directory=str(path), collection_metadata={'hnsw:space': 'cosine'})
    # Rebuild this assignment's collection to avoid stale or duplicate chunks.
    store.reset_collection()
    store.add_documents(chunks, ids=[str(i) for i in range(len(chunks))])
    return Chroma(collection_name='knowledge', embedding_function=model, persist_directory=str(path))


def run_all(chunks):
    # Tasks 1 and 2: same chunks, measured embedding time (excludes initialization).
    models = {}
    measurements = {}
    for backend in ('openai', 'huggingface', 'ollama'):
        print('\nTask', {'openai': 1, 'huggingface': 2, 'ollama': 6}[backend])
        models[backend] = embedding_model(backend)
        measurements[backend] = measure(models[backend], chunks, backend)
    print('\nTasks 2, 3, 6: compare dimensions and elapsed times:')
    for backend, (vectors, elapsed) in measurements.items():
        print(backend, len(vectors[0]), round(elapsed, 3))
    print('OpenAI: hosted API, key and usage cost. Hugging Face: local model download and compute. Ollama: local server and model download. Speed depends on hardware/network.')
    model = models['openai']
    print('\nTask 4: cosine similarity search')
    search = make_search(model, chunks, measurements['openai'][0])
    for query in QUERIES:
        print('\nQuery:', query)
        show(search(query))
    print('\nTask 5: LangChain abstraction')
    store = InMemoryVectorStore(model)
    store.add_documents(chunks)
    show(store.similarity_search(QUERIES[0], k=3))
    for kind in ('faiss', 'chroma'):
        print('\nTask', 7 if kind == 'faiss' else 8, kind)
        store = build_store(chunks, model, 'openai', kind)
        show(store.similarity_search(QUERIES[0], k=3))
    print('\nTasks 9 and 11: see README.md for conceptual answers.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backend', choices=['openai', 'huggingface', 'ollama'], default='huggingface')
    parser.add_argument('--store', choices=['faiss', 'chroma'], default='faiss')
    parser.add_argument('--all', action='store_true', help='Run all three embedding models and both stores')
    parser.add_argument('--offline', action='store_true', help='Skip website loading only')
    parser.add_argument('--query', default=None)
    args = parser.parse_args()
    chunks = load_chunks(args.offline)
    if args.all:
        run_all(chunks)
    print('\nTask 10: end-to-end pipeline')
    model = embedding_model(args.backend)
    store = build_store(chunks, model, args.backend, args.store)
    for query in ([args.query] if args.query else QUERIES):
        print('\nQuery:', query)
        show(store.similarity_search(query, k=3))
    if args.query is None:
        while True:
            query = input('\nSearch (q to quit): ').strip()
            if query.lower() == 'q':
                break
            if query:
                show(store.similarity_search(query, k=3))


if __name__ == '__main__':
    main()
