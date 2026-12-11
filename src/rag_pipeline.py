from langchain_community.llms import Ollama
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from typing import Dict, Any

def get_llm(model_name: str = "phi3", temperature: float = 0.7):
    """
    Initializes the local Ollama LLM.
    """
    return Ollama(
        model=model_name,
        temperature=temperature,
        base_url="http://localhost:11434"
    )

def create_rag_chain(vector_store, llm):
    """
    Creates a retrieval-augmented generation chain.
    """
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    
    system_prompt = (
        "You are DocuMind, a helpful and precise AI assistant. "
        "Use the following pieces of retrieved context to answer the user's question. "
        "If you don't know the answer based on the context, just say that you don't know. "
        "Keep the answer concise, well-structured, and easy to read. "
        "\n\n"
        "Context:\n"
        "{context}"
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])

    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)
    
    return rag_chain

def run_query(rag_chain, query: str) -> Dict[str, Any]:
    """
    Runs the query and formats the result.
    """
    response = rag_chain.invoke({"input": query})
    
    # Extract sources
    sources = []
    if "context" in response:
        for doc in response["context"]:
            source_info = {
                "content": doc.page_content,
                "source": doc.metadata.get("source_file", "Unknown"),
                "page": doc.metadata.get("page", "N/A")
            }
            sources.append(source_info)
            
    return {
        "answer": response.get("answer", "No answer generated."),
        "sources": sources
    }
