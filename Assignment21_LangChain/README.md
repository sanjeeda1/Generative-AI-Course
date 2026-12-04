# Assignment 21: LangChain Document Loaders & Text Splitters

Personal Knowledge Assistant preprocessing demonstration. All sample local data is fictional and created for this assignment.

## Setup (Python 3.10+; use a fresh virtual environment)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe assignment21.py
```

No API key, LLM calls or vector database required. Internet access is necessary for tasks 5 and 11 (web portion). The example URL is https://example.com/. If unavailable, the script prints the error and continues; rerun when connected.

## Tasks
1. TextLoader: count, preview and metadata.
2. CSVLoader: convert each product row into a document.
3. PyPDFLoader: load and preview PDF pages.
4. DirectoryLoader: use appropriate loader for each file extension.
5. WebBaseLoader: display first 500 available characters.
6. Conceptual: context limits and chunking.
7. CharacterTextSplitter: 200 characters, 40 overlap.
8. RecursiveCharacterTextSplitter: same settings and compare output.
9. Page-aware PDF chunks retaining page metadata.
10. Semantic splitting explanation: optional embedding demo omitted.
11. Reusable local and web loading/splitting function.
12. Loader selection, splitter selection and overlap explanation.

## References
- https://reference.langchain.com/python/langchain-community/document_loaders/web_base/WebBaseLoader
- https://reference.langchain.com/python/langchain-community/document_loaders/directory/DirectoryLoader
- https://reference.langchain.com/python/langchain-text-splitters/character/CharacterTextSplitter

## Validation
Python syntax and sample PDF checked. Full LangChain execution requires installing the dependencies; web loading requires internet access.
