# PDF Digester — Backend

FastAPI backend for **PDF Digester**, a Retrieval-Augmented Generation (RAG) service that parses uploaded PDFs, chunks text, stores vector embeddings in Pinecone, and answers user questions with conversational memory via Groq.

## Tech Stack

- **API Framework:** FastAPI + Uvicorn
- **Orchestration:** LangChain
- **PDF Parsing:** `pypdf`
- **Text Splitting:** `RecursiveCharacterTextSplitter` (`chunk_size=300`, `chunk_overlap=50`)
- **Embeddings:** `fastembed` (`sentence-transformers/all-MiniLM-L6-v2`, 384 dimensions)
- **Vector Database:** Pinecone (index: `pdf-digester`, cosine metric)
- **LLM:** Groq (`groq:openai/gpt-oss-120b`)

## Project Structure

```text
backend/
├── pyproject.toml
├── requirements.txt
└── src/
    ├── main.py                              # FastAPI app & endpoints
    ├── backend/auth/login.py                # Auth helper (WIP)
    └── langchain/
        ├── pdf_reader.py                    # Extracts page text from PDF bytes
        ├── text_splitters.py                # Splits pages into overlapping chunks
        ├── messages.py                      # Prompt template & in-memory chat_history
        ├── chat_llm_model.py                # Groq LLM chain invocation
        └── embedding/
            ├── embedding_llm_model.py       # FastEmbed + Pinecone index setup & upsert
            ├── search_embedding.py          # Similarity search against Pinecone
            └── deleteEmbeddings.py          # Clears all vectors in Pinecone index
```

## API Endpoints

| Method | Path | Request | Description |
| --- | --- | --- | --- |
| `POST` | `/upload-pdf` | `multipart/form-data` (`file`: `.pdf`) | Extracts text, chunks it, and embeds vectors into Pinecone. |
| `POST` | `/generate-llm` | JSON `{"question": "..."}` | Retrieves top-5 context chunks, runs Groq LLM with `chat_history`, and returns `llm_response`, `chat_history`, and `question`. |
| `POST` | `/clearchat` | — | Clears in-memory `chat_history` and deletes all vectors from the Pinecone index. |

## Environment Variables

Create a `.env` file in `backend/`:

```env
GROQ_API_KEY=your_groq_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

## Running Locally

Using `uv` (Python >= 3.14):

```bash
cd backend
uv sync
uv run uvicorn src.main:app --reload --port 8000
```

Or with `pip` / virtual environment:

```bash
cd backend
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000
```

## Planned Improvements

- Fix `vector_search(question)` in `src/langchain/embedding/search_embedding.py` to query using the incoming `question` argument.
- Add Pydantic request/response schemas and proper error handling when LLM calls fail.
- Add user authentication and per-user Pinecone namespaces / metadata filtering.
