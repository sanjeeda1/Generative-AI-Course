"""Assignment 21: LangChain Document Loaders & Text Splitters."""
from pathlib import Path
import os

os.environ.setdefault('USER_AGENT', 'GenAI-Course-Assignment21/1.0')
from langchain_community.document_loaders import (
    TextLoader, CSVLoader, PyPDFLoader, DirectoryLoader, WebBaseLoader
)
from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter

DATA = Path(__file__).resolve().parent / 'data'
URL = 'https://example.com/'


def load_directory(path):
    documents = []
    for pattern, loader, kwargs in [
        ('**/*.txt', TextLoader, {'encoding': 'utf-8'}),
        ('**/*.csv', CSVLoader, {'encoding': 'utf-8'}),
        ('**/*.pdf', PyPDFLoader, {}),
    ]:
        documents.extend(DirectoryLoader(str(path), glob=pattern,
                         loader_cls=loader, loader_kwargs=kwargs).load())
    return documents


def load_web(url):
    return WebBaseLoader(url, requests_kwargs={'timeout': 20},
                         raise_for_status=True).load()


def recursive_splitter():
    return RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=40,
        separators=['\n\n', '\n', '. ', ' ', ''])


# Task 11: Unified preprocessing pipeline (reusable function)
def load_and_split_documents(path_or_url):
    value = str(path_or_url)
    if value.startswith(('https://', 'http://')):
        documents = load_web(value)
    else:
        path = Path(value)
        if path.is_dir():
            documents = load_directory(path)
        elif path.suffix.lower() == '.txt':
            documents = TextLoader(str(path), encoding='utf-8').load()
        elif path.suffix.lower() == '.csv':
            documents = CSVLoader(str(path), encoding='utf-8').load()
        elif path.suffix.lower() == '.pdf':
            documents = PyPDFLoader(str(path)).load()
        else:
            raise ValueError('Unsupported document type')
    return recursive_splitter().split_documents(documents)


def main():
    print('\nTask 1: Text Loader')
    text_docs = TextLoader(str(DATA / 'notes.txt'), encoding='utf-8').load()
    print('Documents:', len(text_docs))
    print('Preview:', text_docs[0].page_content[:300])
    print('Metadata:', text_docs[0].metadata)

    print('\nTask 2: CSV Loader')
    csv_docs = CSVLoader(str(DATA / 'products.csv'), encoding='utf-8').load()
    print('Row documents:', len(csv_docs))
    print(csv_docs[0].page_content)

    print('\nTask 3: PDF Loader')
    pdf_docs = PyPDFLoader(str(DATA / 'company_guide.pdf')).load()
    print('Total pages:', len(pdf_docs))
    print(pdf_docs[0].page_content)

    print('\nTask 4: Directory Loader')
    local_docs = load_directory(DATA)
    print('Total documents:', len(local_docs))
    for doc in local_docs:
        print(doc.metadata.get('source'), '| page:', doc.metadata.get('page'), '| row:', doc.metadata.get('row'))
    assert len(local_docs) == len(text_docs) + len(csv_docs) + len(pdf_docs)
    print('All three file types loaded successfully.')

    print('\nTask 5: WebBase Loader')
    try:
        web_docs = load_web(URL)
        print(web_docs[0].page_content.strip()[:500])
    except Exception as error:
        print('Web loading unavailable:', error)

    print('\nTask 6: Why text splitting is required')
    print('LLMs have finite context windows. Chunking reduces input size, enables focused retrieval and preserves manageable units of context.')

    print('\nTask 7: Length-Based Text Splitter')
    length_splitter = CharacterTextSplitter(separator='', chunk_size=200, chunk_overlap=40)
    length_chunks = length_splitter.split_documents(local_docs)
    print('Number of chunks:', len(length_chunks))
    print('Sample:', length_chunks[0].page_content)

    print('\nTask 8: Text Structure-Based Splitter')
    recursive_chunks = recursive_splitter().split_documents(local_docs)
    print('Recursive splitter tries paragraph, line, sentence-like and word boundaries before individual characters.')
    print('Length-based chunks:', len(length_chunks))
    print('Recursive chunks:', len(recursive_chunks))
    print('Sample:', recursive_chunks[0].page_content)
    print('Maximum chunk lengths:', max(len(c.page_content) for c in length_chunks), max(len(c.page_content) for c in recursive_chunks))

    print('\nTask 9: Document Structure-Based Splitting')
    # Each PDF page remains a separate source document; page metadata is retained.
    page_chunks = recursive_splitter().split_documents(pdf_docs)
    for chunk in page_chunks:
        print('Page:', chunk.metadata['page'] + 1, '|', chunk.page_content[:200])

    print('\nTask 10: Semantic Meaning-Based Splitting')
    print('Semantic chunking groups related sentences by meaning. Embeddings represent sentences as vectors; changes in similarity can indicate topic boundaries. Optional embedding demo omitted to avoid extra dependencies.')

    print('\nTask 11: Unified Preprocessing Pipeline')
    print('Local directory chunks:', len(load_and_split_documents(DATA)))
    try:
        chunks = load_and_split_documents(URL)
        print('Web URL chunks:', len(chunks))
        print('Sample:', chunks[0].page_content)
    except Exception as error:
        print('Web pipeline unavailable:', error)

    print('\nTask 12: Observations & Insights')
    print('TXT: TextLoader; CSV: CSVLoader; PDF: PyPDFLoader; directory: DirectoryLoader; web: WebBaseLoader.')
    print('Small text: CharacterTextSplitter; large PDFs: page-aware recursive splitting; web: recursive splitting, preferably respecting HTML sections when available.')
    print('Chunk overlap repeats boundary context, reducing loss of information across chunks. Excessive overlap increases redundancy.')


if __name__ == '__main__':
    main()
