import streamlit as st
import os

from components.sidebar import render_sidebar
from components.document_panel import render_document_panel
from components.chat_ui import display_message, display_sources
from src.rag_pipeline import get_llm, create_rag_chain, run_query
from src.vector_store import load_vector_store
from src.embeddings import get_embeddings

st.set_page_config(
    page_title="DocuMind - Workspace",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Chat UI
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

/* --- Global Background System --- */
[data-testid="stAppViewContainer"] {
    background-color: #09090b; /* Zinc 950 */
    background-image: 
        radial-gradient(ellipse at 50% 0%, rgba(30, 58, 138, 0.08) 0%, transparent 60%);
    background-attachment: fixed;
    color: #e2e8f0;
    font-family: 'Inter', sans-serif;
}
[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #0f1115 !important;
    border-right: 1px solid rgba(255, 255, 255, 0.03);
}

/* Base text */
p, div, span, h1, h2, h3 {
    font-family: 'Inter', sans-serif;
}

/* Title */
h3 {
    font-weight: 600;
    color: #f8fafc;
    margin-bottom: 1.5rem;
}

/* Clean up Streamlit main block padding */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 8rem !important; /* Extra space for sticky input */
    max-width: 1400px !important; /* Wider max-width for better dual-panel scaling */
    transition: max-width 0.3s ease;
}

/* Document Panel styling inside column */
[data-testid="column"]:nth-child(3) {
    background-color: rgba(24, 24, 27, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 16px;
    padding: 1.5rem;
    height: calc(100vh - 4rem);
    position: sticky;
    top: 2rem;
    box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.3);
    min-width: 280px; /* Prevent shrinking awkwardly when sidebar opens */
    transition: all 0.3s ease;
}

/* Chat Input styling - Sticky Bottom */
[data-testid="stBottomBlockContainer"] {
    padding-bottom: 2rem;
    background: linear-gradient(to top, #09090b 80%, transparent); /* Fade effect */
}

[data-testid="stChatInput"] {
    background-color: rgba(24, 24, 27, 0.6) !important; /* Blends better with dark background */
    backdrop-filter: blur(24px) !important;
    border: 1px solid rgba(255, 255, 255, 0.06) !important; /* Softer, low opacity outline */
    border-radius: 32px !important;
    padding: 0.5rem 1rem !important;
    box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.05) !important; /* Subtle inner light, no harsh border glow */
    transition: all 0.3s ease !important;
}

[data-testid="stChatInput"] textarea {
    font-size: 1.05rem !important;
}

[data-testid="stChatInput"]:focus-within {
    border-color: rgba(147, 197, 253, 0.25) !important; /* Minimal focus ring */
    box-shadow: 0 8px 30px -4px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(147, 197, 253, 0.15) !important; /* Clean, minimal glow */
    transform: translateY(-1px);
}

/* Chat Message Styling */
[data-testid="stChatMessage"] {
    padding: 1.25rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    background-color: transparent;
    line-height: 1.6;
}

/* User Message Bubble */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background-color: rgba(39, 39, 42, 0.3);
    border: 1px solid rgba(255, 255, 255, 0.03);
}

/* AI Message Bubble */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    background-color: transparent;
}

/* Avatars */
[data-testid="chatAvatarIcon-user"] {
    background-color: #3b82f6;
}
[data-testid="chatAvatarIcon-assistant"] {
    background-color: #18181b;
    border: 1px solid rgba(255, 255, 255, 0.1);
}

</style>
""", unsafe_allow_html=True)

def initialize_session():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "selected_model" not in st.session_state:
        st.session_state.selected_model = "phi3"
    if "temperature" not in st.session_state:
        st.session_state.temperature = 0.7
    if "index_ready" not in st.session_state:
        st.session_state.index_ready = False

def main():
    initialize_session()
    
    # Render Left Sidebar
    render_sidebar()
    
    # Layout: Chat Area (Center), Document System (Right)
    col_chat, col_spacer, col_docs = st.columns([6, 0.4, 3])
    
    # --- Right Panel (Document System) ---
    with col_docs:
        render_document_panel()
        
    # --- Center Chat Area ---
    with col_chat:
        # Initialize pending state if not present
        if "pending_generation" not in st.session_state:
            st.session_state.pending_generation = False

        # Container for chat messages
        chat_container = st.container(border=False)
        
        with chat_container:
            if not st.session_state.messages:
                # --- Empty State ---
                # Stable top spacing to visually center the block
                st.markdown("<div style='height: 10vh; min-height: 40px;'></div>", unsafe_allow_html=True)
                
                # Premium Greeting CSS
                st.markdown("""
                <style>
                .greeting-title {
                    text-align: center;
                    font-family: 'Inter', sans-serif;
                    font-weight: 600;
                    font-size: 1.5rem;
                    margin-bottom: 1.2rem;
                    letter-spacing: 0.04em;
                    background: linear-gradient(90deg, #93c5fd 0%, #c084fc 100%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                }
                .main-heading {
                    text-align: center;
                    font-family: 'Inter', sans-serif;
                    font-weight: 700;
                    font-size: 2.4rem;
                    letter-spacing: -0.02em;
                    line-height: 1.15;
                    margin-bottom: 2.5rem;
                    background: linear-gradient(135deg, #ffffff 0%, #e2e8f0 100%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                    filter: drop-shadow(0 4px 12px rgba(255, 255, 255, 0.08));
                }
                </style>
                """, unsafe_allow_html=True)
                
                user_name = st.session_state.get("user_name")
                greeting_text = f"Hi, {user_name}! " if user_name else "Hi there! "
                st.markdown(f"<div class='greeting-title'>{greeting_text}</div>", unsafe_allow_html=True)
                st.markdown("<div class='main-heading'>What would you like to learn from your document?</div>", unsafe_allow_html=True)
                
                # Suggestion Chips
                # We use columns but override flex behavior to center them
                st.markdown("<div class='suggestion-chips-wrapper'>", unsafe_allow_html=True)
                col1, col2 = st.columns([1,1])
                st.markdown("</div>", unsafe_allow_html=True)
                
                # Custom CSS for compact suggestion chips
                st.markdown("""
                <style>
                /* Make the container center its contents */
                [data-testid="column"]:first-child div[data-testid="stHorizontalBlock"]:has(div.stButton) {
                    justify-content: center;
                    gap: 0.8rem;
                }
                /* Override column width to be auto */
                [data-testid="column"]:first-child div[data-testid="stHorizontalBlock"]:has(div.stButton) > [data-testid="column"] {
                    width: auto !important;
                    flex: 0 1 auto !important;
                    min-width: 0 !important;
                }
                /* Pill-shaped button styling */
                [data-testid="column"]:first-child div[data-testid="stHorizontalBlock"] div.stButton > button {
                    min-height: auto;
                    height: auto;
                    padding: 0.5rem 1.2rem;
                    border-radius: 9999px;
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    background-color: rgba(24, 24, 27, 0.5);
                    color: #cbd5e1;
                    transition: all 0.2s ease;
                    display: inline-flex;
                    align-items: center;
                    justify-content: center;
                }
                [data-testid="column"]:first-child div[data-testid="stHorizontalBlock"] div.stButton > button:hover {
                    border-color: rgba(96, 165, 250, 0.5);
                    background-color: rgba(30, 58, 138, 0.2);
                    color: #f8fafc;
                    transform: translateY(-1px);
                }
                [data-testid="column"]:first-child div[data-testid="stHorizontalBlock"] div.stButton > button p {
                    margin: 0;
                    font-size: 0.85rem;
                    font-weight: 500;
                }
                </style>
                """, unsafe_allow_html=True)
                
                with col1:
                    if st.button("✨ Summarize", use_container_width=True):
                        st.session_state.messages.append({"role": "user", "content": "Summarize this document"})
                        st.session_state.pending_generation = True
                        st.rerun()
                with col2:
                    if st.button("💡 Key insights", use_container_width=True):
                        st.session_state.messages.append({"role": "user", "content": "Find key insights"})
                        st.session_state.pending_generation = True
                        st.rerun()
                
                # Stable bottom spacing to prevent overlap with sticky chat input
                st.markdown("<div style='height: 15vh; min-height: 80px;'></div>", unsafe_allow_html=True)
            else:
                # --- Active Chat State ---
                for msg in st.session_state.messages:
                    display_message(msg["role"], msg["content"])
                    if "sources" in msg and msg["sources"]:
                        display_sources(msg["sources"])
                
                # Handle Pending Generation
                if st.session_state.pending_generation:
                    prompt = st.session_state.messages[-1]["content"]
                    
                    if st.session_state.index_ready:
                        with st.chat_message("assistant", avatar="🧠"):
                            spinner_placeholder = st.empty()
                            with spinner_placeholder:
                                with st.spinner("Thinking..."):
                                    try:
                                        embeddings = get_embeddings()
                                        vector_store = load_vector_store(embeddings)
                                        
                                        if vector_store:
                                            llm = get_llm(st.session_state.selected_model, st.session_state.temperature)
                                            rag_chain = create_rag_chain(vector_store, llm)
                                            
                                            result = run_query(rag_chain, prompt)
                                            answer = result["answer"]
                                            sources = result.get("sources", [])
                                        else:
                                            answer = "Index not found. Please reload documents."
                                            sources = []
                                    except Exception as e:
                                        answer = f"Error generating response: {e}"
                                        sources = []
                                        
                            # Clear spinner
                            spinner_placeholder.empty()
                            
                            # Simulate Streaming
                            import time
                            def stream_data(text):
                                chunk_size = 4
                                for i in range(0, len(text), chunk_size):
                                    yield text[i:i+chunk_size]
                                    time.sleep(0.015)
                            
                            st.write_stream(stream_data(answer))
                            
                            if sources:
                                display_sources(sources)
                                
                            # Save to session state
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": answer,
                                "sources": sources
                            })
                    else:
                        with st.chat_message("assistant", avatar="🧠"):
                            answer = "No index available. Please upload and index documents first."
                            import time
                            def stream_data(text):
                                chunk_size = 4
                                for i in range(0, len(text), chunk_size):
                                    yield text[i:i+chunk_size]
                                    time.sleep(0.015)
                            
                            st.write_stream(stream_data(answer))
                            
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": answer
                            })
                    
                    # Generation complete, clear pending flag
                    st.session_state.pending_generation = False
                    
        # Fixed Bottom Input Bar
        if prompt := st.chat_input("Ask anything about your documents..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            st.session_state.pending_generation = True
            st.rerun()

if __name__ == "__main__":
    main()
