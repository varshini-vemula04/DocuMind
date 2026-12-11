import os
from langchain_community.embeddings import HuggingFaceEmbeddings

def get_embeddings(model_name: str = "all-MiniLM-L6-v2"):
    """
    Returns a HuggingFace embeddings model.
    """
    return HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': False}
    )
