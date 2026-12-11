import streamlit as st

def display_message(role, content):
    """
    Displays a chat message using Streamlit's native chat elements.
    """
    if role == "user":
        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(content)
    else:
        with st.chat_message("assistant", avatar="🧠"):
            st.markdown(content)

def display_sources(sources):
    """
    Displays sources cleanly below the answer using Streamlit expanders/cards.
    """
    if not sources:
        return
        
    st.markdown("#### Sources")
    
    # We can use columns to make it look like cards, or just expanders
    for i, src in enumerate(sources):
        source_name = src.get("source", "Unknown")
        page = src.get("page", "N/A")
        content = src.get("content", "")
        
        with st.expander(f"📄 {source_name} (Page: {page})"):
            st.markdown(f"```text\n{content}\n```")
