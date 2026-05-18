import streamlit as st
import utils.pdf_utils as pdf_utils
import utils.rag_utils as rag_utils
from utils.database import get_connection

def render_pdf_assistant():
    st.markdown("<h1 class='gradient-text'>AI PDF Research Assistant</h1>", unsafe_allow_html=True)
    st.write("Upload PDFs and chat with them using Advanced RAG.")
    
    if not __import__('os').getenv('GOOGLE_API_KEY'):
        st.error('GOOGLE_API_KEY is missing. Please set it in Settings to enable PDF assistant features.')
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<div class='glass-card'><h3>Upload Document</h3></div>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
        
        if uploaded_file is not None:
            if st.button("Process Document"):
                with st.spinner("Extracting and processing text..."):
                    text = pdf_utils.extract_text_from_pdf(uploaded_file)
                    st.session_state['pdf_text'] = text
                    st.session_state['pdf_chunks'] = rag_utils.chunk_text(text)
                    
                    embeddings = rag_utils.get_embeddings(st.session_state['pdf_chunks'])
                    if not embeddings:
                        st.error("Failed to generate document embeddings. Please check your API quota.")
                    else:
                        st.session_state['pdf_embeddings'] = embeddings
                        
                        # Log upload to DB
                        conn = get_connection()
                        try:
                            cursor = conn.cursor()
                            cursor.execute("INSERT INTO uploads (user_id, filename, file_type) VALUES (?, ?, ?)", 
                                           (st.session_state['user_id'], uploaded_file.name, "pdf"))
                            conn.commit()
                        finally:
                            conn.close()
                        
                        st.success("Document processed! You can now chat with it.")
                    
    with col2:
        st.markdown("<div class='glass-card'><h3>Chat with Document</h3></div>", unsafe_allow_html=True)
        model_choice = st.selectbox("Select Intelligence Engine", ["Gemini"], index=0)
        
        if "pdf_chat_history" not in st.session_state:
            st.session_state["pdf_chat_history"] = []
            
        for msg in st.session_state["pdf_chat_history"]:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
                
        user_query = st.chat_input("Ask a question about the PDF...")
        
        if user_query:
            if 'pdf_embeddings' not in st.session_state or not st.session_state['pdf_embeddings']:
                st.warning("Please upload and process a document first.")
            else:
                st.session_state["pdf_chat_history"].append({"role": "user", "content": user_query})
                with st.chat_message("user"):
                    st.write(user_query)
                    
                with st.spinner("Analyzing document..."):
                    context = rag_utils.retrieve_context(user_query, st.session_state['pdf_chunks'], st.session_state['pdf_embeddings'])
                    response = rag_utils.generate_rag_response(user_query, context, model_choice=model_choice)
                    
                st.session_state["pdf_chat_history"].append({"role": "assistant", "content": response})
                with st.chat_message("assistant"):
                    st.write(response)
