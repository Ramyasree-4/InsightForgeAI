import streamlit as st
from utils.ai_engine import engine

def render_presentation():
    st.markdown("<h1 class='gradient-text'>AI Presentation Generator</h1>", unsafe_allow_html=True)
    st.write("Generate structured presentation outlines and slide content.")
    if not __import__('os').getenv('GOOGLE_API_KEY'):
        st.error('GOOGLE_API_KEY is missing. Please set it in Settings to enable Presentation generation.')
    
    topic = st.text_input("Presentation Topic / Title")
    audience = st.text_input("Target Audience (e.g., Investors, Technical Team)")
    num_slides = st.slider("Number of Slides", min_value=3, max_value=15, value=5)
    
    if st.button("Generate Presentation Outline"):
        if not topic:
            st.warning("Please enter a topic.")
        else:
            with st.spinner("Generating slides..."):
                prompt = f"Create a presentation outline for the topic: '{topic}'. The audience is '{audience}'. Generate exactly {num_slides} slides. For each slide, provide a Title and 3-4 bullet points of content. Format clearly."
                
                content = engine.generate_gemini(prompt)
                
                st.markdown("<div class='glass-card'><h3>Generated Presentation</h3></div>", unsafe_allow_html=True)
                st.markdown(content)
