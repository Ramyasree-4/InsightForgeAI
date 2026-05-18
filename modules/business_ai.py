import streamlit as st
from utils.ai_engine import engine
from utils.database import get_connection

def render_business_ai():
    st.markdown("<h1 class='gradient-text'>Business Intelligence Engine</h1>", unsafe_allow_html=True)
    st.write("Generate strategic reports using Gemini's advanced reasoning.")
    if not __import__('os').getenv('GOOGLE_API_KEY'):
        st.error('GOOGLE_API_KEY is missing. Please set it in Settings to enable Business AI features.')
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<div class='glass-card'><h4>Report Settings</h4></div>", unsafe_allow_html=True)
        company_name = st.text_input("Company/Product Name")
        industry = st.text_input("Industry")
        report_type = st.selectbox("Report Type", ["SWOT Analysis", "Competitor Analysis", "Market Trend Prediction", "Executive Summary"])
        
        generate = st.button("Generate Report")
        
    with col2:
        if generate:
            if not company_name or not industry:
                st.warning("Please provide Company Name and Industry.")
            else:
                with st.spinner(f"Generating {report_type}..."):
                    prompt = f"Act as a top-tier business consultant. Create a detailed {report_type} for '{company_name}' operating in the '{industry}' industry. Use bullet points and professional language. Provide strategic recommendations at the end."
                    report_content = engine.generate_gemini(prompt)
                    
                    st.markdown(f"<div class='glass-card'><h3>{report_type}</h3></div>", unsafe_allow_html=True)
                    st.markdown(report_content)
                    
                    # Save to DB
                    conn = get_connection()
                    try:
                        cursor = conn.cursor()
                        cursor.execute("INSERT INTO reports (user_id, report_type, content) VALUES (?, ?, ?)",
                                       (st.session_state['user_id'], report_type, report_content))
                        conn.commit()
                    finally:
                        conn.close()
