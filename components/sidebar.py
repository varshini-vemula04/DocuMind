import streamlit as st

def render_sidebar():
    """
    Renders the left sidebar for DocuMind settings and navigation.
    """
    with st.sidebar:
        st.title("🧠 DocuMind")
        st.markdown("---")
        
        if st.button("➕ New Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
            
        st.markdown("### Profile")
        if not st.session_state.get("user_name"):
            def save_name():
                if st.session_state.name_input_widget:
                    st.session_state.user_name = st.session_state.name_input_widget
            
            st.text_input(
                "Your Name", 
                placeholder="Enter your name...", 
                key="name_input_widget", 
                on_change=save_name,
                label_visibility="collapsed"
            )
        else:
            st.markdown(f"👤 **{st.session_state.user_name}**")
            
        st.markdown("---")
        st.markdown("### Settings")
        
        # Model Selector
        models = ["phi3:mini", "tinyllama", "llama3"]
        default_idx = 0
        
        st.session_state.selected_model = st.selectbox(
            "Select Model",
            options=models,
            index=default_idx
        )
        
        # Temperature Slider
        st.session_state.temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1
        )
        
        st.markdown("---")
        st.markdown("### Navigation")
        if st.button("🏠 Back to Home", use_container_width=True):
            st.switch_page("app.py")
