import streamlit as st
import os
from src.embeddings import get_embeddings
from src.vector_store import build_vector_store, clear_vector_store, TEMP_DIR

def render_document_panel():
    """
    Renders the right panel/expander for document management.
    """
    st.markdown("### 📄 Document System")
    
    st.markdown("""
    <style>
    /* File Uploader styling */
    [data-testid="stFileUploader"] section {
        border: 2px dashed rgba(255, 255, 255, 0.2) !important;
        background-color: rgba(0, 0, 0, 0.2) !important;
        border-radius: 12px;
        transition: all 0.2s ease;
    }
    [data-testid="stFileUploader"] section:hover {
        border-color: #3b82f6 !important;
        background-color: rgba(59, 130, 246, 0.05) !important;
    }
    
    /* Document Panel Buttons */
    /* Primary (Load Index) */
    [data-testid="column"]:nth-child(3) div.stButton > button:first-child[kind="primary"] {
        background: linear-gradient(180deg, #3b82f6, #2563eb);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        font-weight: 500;
    }
    /* Secondary (Reset Index) */
    [data-testid="column"]:nth-child(3) div.stButton > button:first-child[kind="secondary"] {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.05);
        color: #94a3b8;
    }
    [data-testid="column"]:nth-child(3) div.stButton > button:first-child[kind="secondary"]:hover {
        background-color: rgba(255, 255, 255, 0.1);
        color: #e2e8f0;
    }
    </style>
    """, unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Upload files", 
        type=["pdf", "txt", "docx"], 
        accept_multiple_files=True
    )
    
    if st.button("⚡ Load Index", type="primary", use_container_width=True):
        if uploaded_files:
            with st.spinner("Processing and Indexing..."):
                if not os.path.exists(TEMP_DIR):
                    os.makedirs(TEMP_DIR)
                    
                file_paths = []
                for file in uploaded_files:
                    path = os.path.join(TEMP_DIR, file.name)
                    with open(path, "wb") as f:
                        f.write(file.getbuffer())
                    file_paths.append(path)
                
                try:
                    embeddings = get_embeddings()
                    vs = build_vector_store(file_paths, embeddings)
                    if vs:
                        st.session_state.index_ready = True
                        st.success("✅ Index ready!")
                    else:
                        st.error("Could not extract text.")
                except Exception as e:
                    st.error(f"Error building index: {e}")
        else:
            st.warning("Please upload files first.")
            
    if st.button("↺ Reset Index", use_container_width=True):
        clear_vector_store()
        st.session_state.index_ready = False
        st.success("Index reset successfully.")
        
    if st.session_state.get("index_ready", False):
        st.info("Status: **✅ Index Ready**")
    else:
        st.warning("Status: **⚠️ No Index**")
