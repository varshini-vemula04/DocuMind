# DocuMind

A local Retrieval-Augmented Generation (RAG) document chat application built with Streamlit, LangChain, FAISS, and Ollama. Upload `.pdf`, `.txt`, or `.docx` documents, index them locally with HuggingFace sentence embeddings, and ask questions with cited source snippets.

## Tech Stack

- **UI**: Streamlit (`app.py`, `pages/chat.py`, `components/`)
- **LLM Inference**: Ollama (`phi3`, `phi3:mini`, `tinyllama`, `llama3` via `http://localhost:11434`)
- **RAG & Orchestration**: LangChain
- **Embeddings**: `sentence-transformers` (`all-MiniLM-L6-v2` on CPU)
- **Vector Store**: FAISS (`faiss-cpu`)
- **Document Loaders**: `pypdf`, `docx2txt`, UTF-8 text loader

## Project Structure

```text
├── .streamlit/config.toml
├── components/
│   ├── chat_ui.py
│   ├── document_panel.py
│   └── sidebar.py
├── pages/
│   └── chat.py
├── src/
│   ├── embeddings.py
│   ├── rag_pipeline.py
│   └── vector_store.py
├── app.py
└── requirements.txt
```

## Local Setup & Run

1. **Install & start Ollama**, then pull the default model:
   ```bash
   ollama pull phi3
   ```
   *(Optional models available in the sidebar: `phi3:mini`, `tinyllama`, `llama3`.)*

2. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**:
   ```bash
   streamlit run app.py
   ```
