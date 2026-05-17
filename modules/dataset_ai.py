import streamlit as st
import pandas as pd
from utils.ai_engine import engine
from utils.database import get_connection

def render_dataset_ai():
    st.markdown("<h1 class='gradient-text'>Dataset Intelligence</h1>", unsafe_allow_html=True)
    st.write("Upload CSV or Excel files for automatic analysis and AI insights.")
    
    uploaded_file = st.file_uploader("Upload Dataset", type=["csv", "xlsx"])
    
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
                
            st.session_state["dataset"] = df
            st.session_state["dataset_name"] = uploaded_file.name
            st.success("Dataset loaded successfully!")
        except Exception as e:
            st.error(f"Error loading file: {e}")
            
    if "dataset" in st.session_state:
        df = st.session_state["dataset"]
        st.markdown("<div class='glass-card'><h3>Data Preview</h3></div>", unsafe_allow_html=True)
        st.dataframe(df.head(10), use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("<div class='glass-card'><h3>Summary Statistics</h3></div>", unsafe_allow_html=True)
            st.write(df.describe())
            
        with col2:
            st.markdown("<div class='glass-card'><h3>Missing Values</h3></div>", unsafe_allow_html=True)
            st.write(df.isnull().sum())
            
        st.markdown("<div class='glass-card'><h3>Generate AI Insights</h3></div>", unsafe_allow_html=True)
        if st.button("Analyze Data"):
            with st.spinner("Generating insights..."):
                # Prepare a small sample and info for the LLM
                data_info = f"Columns: {list(df.columns)}\nShape: {df.shape}\nMissing Values: {df.isnull().sum().to_dict()}\nSample:\n{df.head(3).to_string()}"
                prompt = f"Analyze this dataset and provide 3 key business insights and 1 recommendation.\n\nDataset Info:\n{data_info}"
                
                # Using Gemini for fast data summaries
                insights = engine.generate_gemini(prompt)
                st.markdown(insights)
                
                # Save to DB
                conn = get_connection()
                try:
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO analytics_history (user_id, dataset_name, summary) VALUES (?, ?, ?)",
                                   (st.session_state['user_id'], st.session_state["dataset_name"], insights))
                    conn.commit()
                finally:
                    conn.close()
