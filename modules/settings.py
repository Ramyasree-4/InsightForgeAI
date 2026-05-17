import streamlit as st
import os

def render_settings():
    st.markdown("<h1 class='gradient-text'>Settings & Configuration</h1>", unsafe_allow_html=True)
    st.write("Manage your API keys and profile settings.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='glass-card'><h4>API Keys Configuration</h4></div>", unsafe_allow_html=True)
        
        # Load from env to display placeholders
        openai_key = st.text_input("OpenAI API Key", type="password", placeholder=os.getenv("OPENAI_API_KEY", ""))
        claude_key = st.text_input("Anthropic API Key", type="password", placeholder=os.getenv("ANTHROPIC_API_KEY", ""))
        gemini_key = st.text_input("Google API Key", type="password", placeholder=os.getenv("GOOGLE_API_KEY", ""))
        
        if st.button("Save API Keys"):
            # Update env conceptually
            if openai_key: os.environ["OPENAI_API_KEY"] = openai_key
            if claude_key: os.environ["ANTHROPIC_API_KEY"] = claude_key
            if gemini_key: os.environ["GOOGLE_API_KEY"] = gemini_key
            st.success("API keys updated for the current session.")
            
    with col2:
        st.markdown("<div class='glass-card'><h4>Profile</h4></div>", unsafe_allow_html=True)
        st.write(f"**Username:** {st.session_state.get('username', 'Unknown')}")
        st.write(f"**User ID:** {st.session_state.get('user_id', 'Unknown')}")
        
        st.markdown("---")
        st.markdown("<div class='glass-card'><h4>System Info</h4></div>", unsafe_allow_html=True)
        st.write("**Database:** SQLite")
        st.write("**Storage:** In-memory embeddings (Session)")
