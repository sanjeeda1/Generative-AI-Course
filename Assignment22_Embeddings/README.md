# Assignment 22 — Embedding Models, Vector Stores & Similarity Search

Personal Knowledge Search Engine: documents → splitter → embeddings → vector store → similarity search. No chat model or full RAG. The original Assignment 21 TXT, CSV and PDF files are reused; the same public URL (https://example.com/) is loaded at runtime. Chunks are 200 characters with 40-character overlap.

## Windows setup (Python 3.11 recommended)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe assignment22.py
```

Default uses local Hugging Face embeddings and FAISS. First run downloads model weights. Enter q to quit. For a single query:

```powershell
.\.venv\Scripts\python.exe assignment22.py --backend huggingface --store chroma --query "What products are available?"
```

OpenAI: obtain an API key from your API account (usage may cost money). The script securely prompts for it if OPENAI_API_KEY is not set. Do not commit keys. OpenAI receives the document chunks and queries; use only data you may share.

Ollama: install from https://ollama.com/download, start the application/server and run `ollama pull nomic-embed-text` in PowerShell.

```powershell
.\.venv\Scripts\python.exe assignment22.py --backend ollama --store faiss
.\.venv\Scripts\python.exe assignment22.py --all --backend openai --store chroma --query "What products are available?"
```

The --all command executes the model comparison, three OpenAI queries, in-memory retrieval, FAISS save/reload and persistent Chroma retrieval. It requires all three providers configured. --offline skips web loading only, not model download or API calls. Run without it for the full assignment.

## Task 3: OpenAI vs Hugging Face
- OpenAI: managed API, convenient when external processing is acceptable; paid usage and network latency apply.
- Hugging Face: local control, no per-query hosted API fee for the selected model, but needs local CPU/RAM and initial downloads.
- Default dimensions: OpenAI 1536; MiniLM 384. The program measures actual dimensions and elapsed time on identical chunks. Timing excludes model initialization and is not a quality benchmark.
- Ollama uses a local server; performance depends on hardware. Compare actual measured dimensions and timings, not assumed winners.

## Task 9: FAISS vs ChromaDB
FAISS is a vector indexing library, usually searched in memory; LangChain can save and reload its index and document metadata. It suits fast local similarity search and relatively static indexes. Chroma supports persistent collections, document metadata, filtering and updates; it suits evolving knowledge collections. This project rebuilds its own Chroma collection each run to avoid duplicates. Never load an untrusted FAISS pickle.

## Task 11: Observations
1. Embeddings represent text numerically so semantic similarity can be computed beyond exact keyword matches.
2. Vector stores index embeddings and associate them with source text/metadata, enabling convenient retrieval; a database is not strictly necessary for tiny datasets.
3. RAG can use the retrieved chunks as context for a later language model, improving grounding. This assignment stops at retrieval.
4. Keep document and query embeddings from the same model; different embedding spaces are not interchangeable.

## References
https://docs.langchain.com/oss/python/integrations/embeddings

## Validation
Source syntax and archive integrity checked. Full provider and vector-store execution requires dependencies, internet/model downloads, an OpenAI key and running Ollama. No live results are fabricated.
