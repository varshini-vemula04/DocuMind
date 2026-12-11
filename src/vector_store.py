import os
import shutil
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from typing import List
import uuid

# In-memory mapping or persistent path
INDEX_DIR = os.path.join(os.getcwd(), "faiss_index")
TEMP_DIR = os.path.join(os.getcwd(), "temp_uploads")

def load_document(file_path: str):
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        loader = PyPDFLoader(file_path)
    elif ext == ".txt":
        loader = TextLoader(file_path, encoding='utf-8')
    elif ext == ".docx":
        loader = Docx2txtLoader(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    return loader.load()

def build_vector_store(file_paths: List[str], embeddings_model):
    """
    Loads files, chunks them, builds a FAISS index, and saves it to disk.
    """
    all_docs = []
    for fp in file_paths:
        docs = load_document(fp)
        # Ensure we add the filename as metadata
        filename = os.path.basename(fp)
        for d in docs:
            d.metadata["source_file"] = filename
        all_docs.extend(docs)
        
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        length_function=len
    )
    
    chunks = text_splitter.split_documents(all_docs)
    
    if not chunks:
        return None
        
    vector_store = FAISS.from_documents(chunks, embeddings_model)
    
    if not os.path.exists(INDEX_DIR):
        os.makedirs(INDEX_DIR)
    
    # Save the index locally
    vector_store.save_local(INDEX_DIR)
    
    return vector_store

def load_vector_store(embeddings_model):
    """
    Loads existing FAISS index.
    """
    if os.path.exists(INDEX_DIR) and os.path.exists(os.path.join(INDEX_DIR, "index.faiss")):
        return FAISS.load_local(INDEX_DIR, embeddings_model, allow_dangerous_deserialization=True)
    return None

def clear_vector_store():
    """
    Removes existing FAISS index directory and temp uploads.
    """
    if os.path.exists(INDEX_DIR):
        shutil.rmtree(INDEX_DIR)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR)
