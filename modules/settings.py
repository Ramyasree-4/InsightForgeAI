import streamlit as st
import os

def render_settings():
    st.markdown("<h1 class='gradient-text'>Settings & Configuration</h1>", unsafe_allow_html=True)
    st.write("Manage your API keys and profile settings.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='glass-card'><h4>API Keys Configuration</h4></div>", unsafe_allow_html=True)
        
        # Load from env to display placeholder for Google Gemini
        gemini_key = st.text_input("Google API Key (GOOGLE_API_KEY)", type="password", placeholder=os.getenv("GOOGLE_API_KEY", ""))
        
        if st.button("Save API Key"):
            if gemini_key:
                os.environ["GOOGLE_API_KEY"] = gemini_key
                st.success("GOOGLE_API_KEY updated for the current session.")
            else:
                st.info("No key entered. Current session unchanged.")
            
    with col2:
        st.markdown("<div class='glass-card'><h4>Profile</h4></div>", unsafe_allow_html=True)
        st.write(f"**Username:** {st.session_state.get('username', 'Unknown')}")
        st.write(f"**User ID:** {st.session_state.get('user_id', 'Unknown')}")
        
        st.markdown("---")
        st.markdown("<div class='glass-card'><h4>System Info</h4></div>", unsafe_allow_html=True)
        st.write("**Database:** SQLite")
        st.write("**Storage:** In-memory embeddings (Session)")
