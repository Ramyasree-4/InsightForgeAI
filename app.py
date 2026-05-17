import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables FIRST before importing local modules
load_dotenv()

from streamlit_option_menu import option_menu
import utils.database as db
from modules.landing import render_landing
from modules.auth import render_login, render_signup
from modules.dashboard import render_dashboard
from modules.pdf_assistant import render_pdf_assistant
from modules.chatbot import render_chatbot
from modules.dataset_ai import render_dataset_ai
from modules.business_ai import render_business_ai
from modules.sentiment import render_sentiment
from modules.visualization import render_visualization
from modules.presentation import render_presentation
from modules.image_studio import render_image_studio
from modules.settings import render_settings

# Initialize DB on startup
db.init_db()

# Configure Streamlit page
st.set_page_config(
    page_title="InsightForge AI",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Key Validation
missing_keys = [key for key in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY"] if not os.getenv(key)]
if missing_keys:
    st.warning(f"⚠️ **Missing API Keys:** {', '.join(missing_keys)}. Please add them to your `.env` file or configure them in Settings. Some AI features may not work as expected.")

# Load Custom CSS
def load_css():
    css_path = os.path.join("assets", "css", "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Session State Initialization
if "user_id" not in st.session_state:
    st.session_state["user_id"] = None
if "username" not in st.session_state:
    st.session_state["username"] = None

# Sidebar Navigation
with st.sidebar:
    st.markdown("<h2 style='text-align: center;' class='gradient-text'>InsightForge AI</h2>", unsafe_allow_html=True)
    st.markdown("---")
    
    if st.session_state["user_id"] is None:
        selected_menu = option_menu(
            menu_title=None,
            options=["Home", "Login", "Sign Up"],
            icons=["house", "box-arrow-in-right", "person-plus"],
            default_index=0,
            styles={
                "nav-link": {"font-size": "14px", "text-align": "left", "margin":"0px"},
                "nav-link-selected": {"background-color": "#3B82F6"},
            }
        )
    else:
        st.markdown(f"<p style='text-align: center; color: #06B6D4;'>Welcome, {st.session_state['username']}</p>", unsafe_allow_html=True)
        selected_menu = option_menu(
            menu_title=None,
            options=["Dashboard", "AI PDF Assistant", "Dataset Intelligence", "Business AI", 
                     "Sentiment Analysis", "Visualization Center", "AI Chat Assistant", 
                     "Presentation Generator", "AI Image Studio", "Settings", "Logout"],
            icons=["speedometer2", "file-earmark-pdf", "table", "briefcase", 
                   "emoji-smile", "bar-chart", "chat-dots", 
                   "easel", "image", "gear", "box-arrow-left"],
            default_index=0,
            styles={
                "nav-link": {"font-size": "14px", "text-align": "left", "margin":"0px"},
                "nav-link-selected": {"background-color": "#3B82F6"},
            }
        )

# Main Content Routing
if st.session_state["user_id"] is None:
    if selected_menu == "Home":
        render_landing()
    elif selected_menu == "Login":
        render_login()
    elif selected_menu == "Sign Up":
        render_signup()
else:
    if selected_menu == "Logout":
        st.session_state["user_id"] = None
        st.session_state["username"] = None
        st.rerun()
    elif selected_menu == "Dashboard":
        render_dashboard()
    elif selected_menu == "AI PDF Assistant":
        render_pdf_assistant()
    elif selected_menu == "AI Chat Assistant":
        render_chatbot()
    elif selected_menu == "Dataset Intelligence":
        render_dataset_ai()
    elif selected_menu == "Business AI":
        render_business_ai()
    elif selected_menu == "Sentiment Analysis":
        render_sentiment()
    elif selected_menu == "Visualization Center":
        render_visualization()
    elif selected_menu == "Presentation Generator":
        render_presentation()
    elif selected_menu == "AI Image Studio":
        render_image_studio()
    elif selected_menu == "Settings":
        render_settings()
    else:
        st.title(selected_menu)
        st.markdown(f"<div class='glass-card'><h3>{selected_menu} Module Placeholder</h3><p>This module is under construction.</p></div>", unsafe_allow_html=True)
