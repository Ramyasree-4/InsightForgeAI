import streamlit as st
import plotly.graph_objects as go
from utils.ai_engine import engine
from utils.database import get_connection
import re

def render_sentiment():
    st.markdown("<h1 class='gradient-text'>Sentiment Analysis Engine</h1>", unsafe_allow_html=True)
    st.write("Analyze customer reviews, feedback, and text for sentiment and emotion.")
    if not __import__('os').getenv('GOOGLE_API_KEY'):
        st.error('GOOGLE_API_KEY is missing. Please set it in Settings to enable Sentiment Analysis.')
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<div class='glass-card'><h4>Input Text</h4></div>", unsafe_allow_html=True)
        text_input = st.text_area("Paste text or reviews here:", height=200)
        analyze_btn = st.button("Analyze Sentiment")
        
    with col2:
        if analyze_btn and text_input:
            with st.spinner("Analyzing text..."):
                prompt = f"Analyze the sentiment of the following text. Provide a score from 0 (very negative) to 100 (very positive), the primary emotion, and a 1-sentence explanation. Format strictly as:\nScore: [number]\nEmotion: [emotion]\nExplanation: [text]\n\nText:\n{text_input}"
                
                result = engine.generate_gemini(prompt)
                
                # Parse result
                try:
                    score_match = re.search(r"Score:\s*(\d+)", result)
                    score = int(score_match.group(1)) if score_match else 50
                    
                    emotion_match = re.search(r"Emotion:\s*(.*)", result)
                    emotion = emotion_match.group(1).strip() if emotion_match else "Neutral"
                    
                    st.markdown("<div class='glass-card'><h4>Results</h4></div>", unsafe_allow_html=True)
                    
                    # Score gauge
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number",
                        value=score,
                        domain={'x': [0, 1], 'y': [0, 1]},
                        title={'text': "Sentiment Score"},
                        gauge={
                            'axis': {'range': [None, 100]},
                            'bar': {'color': "#06B6D4" if score > 50 else "#8B5CF6" if score == 50 else "#EF4444"},
                            'steps': [
                                {'range': [0, 40], 'color': "rgba(239, 68, 68, 0.2)"},
                                {'range': [40, 60], 'color': "rgba(139, 92, 246, 0.2)"},
                                {'range': [60, 100], 'color': "rgba(6, 182, 212, 0.2)"}
                            ]
                        }
                    ))
                    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font={'color': "#E5E7EB"})
                    st.plotly_chart(fig, use_container_width=True)
                    
                    st.markdown(f"**Primary Emotion:** {emotion}")
                    st.markdown(result)
                    
                    # Save to DB
                    conn = get_connection()
                    cursor = conn.cursor()
                    sentiment_label = "Positive" if score > 60 else "Negative" if score < 40 else "Neutral"
                    cursor.execute("INSERT INTO sentiment_results (user_id, text_input, score, sentiment) VALUES (?, ?, ?, ?)",
                                   (st.session_state['user_id'], text_input[:100]+"...", score, sentiment_label))
                    conn.commit()
                    conn.close()
                    
                except Exception as e:
                    st.error(f"Error parsing sentiment: {e}\nRaw output: {result}")
        elif analyze_btn:
            st.warning("Please enter some text.")
