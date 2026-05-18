import streamlit as st
from utils.ai_engine import engine
from utils.database import get_connection
import uuid

def render_chatbot():
    st.markdown("<h1 class='gradient-text'>AI Chat Assistant (Gemini)</h1>", unsafe_allow_html=True)
    if not __import__('os').getenv('GOOGLE_API_KEY'):
        st.error('GOOGLE_API_KEY is missing. Please set it in Settings to enable Chat features.')
    
    col1, col2 = st.columns([1, 4])
    
    with col1:
        st.markdown("<div class='glass-card'><h4>Settings</h4></div>", unsafe_allow_html=True)
        model_choice = st.radio("Select Model:", ["Gemini Pro"])
        
        if st.button("Clear Chat"):
            st.session_state["chat_messages"] = []
            st.session_state["chat_session_id"] = str(uuid.uuid4())
            st.rerun()
            
    with col2:
        if not st.session_state.get("chat_messages"):
            st.session_state["chat_messages"] = []
        if "chat_session_id" not in st.session_state:
            st.session_state["chat_session_id"] = str(uuid.uuid4())
            
        for msg in st.session_state["chat_messages"]:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
                
        prompt = st.chat_input("Type your message here...")
        
        if prompt:
            st.session_state["chat_messages"].append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.write(prompt)
                
            # Save to DB
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO chat_history (user_id, session_id, role, content, model) VALUES (?, ?, ?, ?, ?)",
                           (st.session_state['user_id'], st.session_state["chat_session_id"], "user", prompt, model_choice))
            conn.commit()
                
            with st.spinner("Thinking..."):
                response = engine.generate_gemini(prompt)
                    
            st.session_state["chat_messages"].append({"role": "assistant", "content": response})
            with st.chat_message("assistant"):
                st.write(response)
                
            cursor.execute("INSERT INTO chat_history (user_id, session_id, role, content, model) VALUES (?, ?, ?, ?, ?)",
                           (st.session_state['user_id'], st.session_state["chat_session_id"], "assistant", response, model_choice))
            conn.commit()
            conn.close()
