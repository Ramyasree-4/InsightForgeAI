import streamlit as st

def render_landing():
    st.markdown("""
    <div style='text-align: center; padding: 4rem 0;'>
        <h1 style='font-size: 4rem;' class='gradient-text'>InsightForge AI</h1>
        <p style='font-size: 1.5rem; color: #E5E7EB;'>The Ultimate Generative AI Business Intelligence Platform</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='glass-card'>
            <h3 class='neon-text-blue'>📊 Dataset Intelligence</h3>
            <p>Upload CSVs and let our AI clean, analyze, and visualize your data instantly.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class='glass-card'>
            <h3 class='neon-text-purple'>📄 PDF Research Assistant</h3>
            <p>Chat with your documents and extract key insights using advanced RAG technology.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class='glass-card'>
            <h3 style='color: #06B6D4;'>💼 Business AI</h3>
            <p>Generate SWOT analyses, competitor reports, and executive summaries.</p>
        </div>
        """, unsafe_allow_html=True)
