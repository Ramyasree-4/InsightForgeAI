import streamlit as st
from utils.ai_engine import engine
import os
import requests
from io import BytesIO

def save_image(url, filename):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            # Need to get absolute path relative to project root
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            save_dir = os.path.join(base_dir, "assets", "generated")
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            file_path = os.path.join(save_dir, filename)
            with open(file_path, "wb") as f:
                f.write(response.content)
            return file_path
        return None
    except Exception as e:
        st.error(f"Failed to save image: {e}")
        return None

def render_image_studio():
    st.markdown("<h1 class='gradient-text'>AI Image Studio</h1>", unsafe_allow_html=True)
    st.write("Generate professional assets for your reports and dashboards.")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<div class='glass-card'><h4>Image Settings</h4></div>", unsafe_allow_html=True)
        prompt = st.text_area("Image Prompt", "A futuristic data center with neon blue and purple lights, glassmorphism style.")
        category = st.selectbox("Category", [
            "AI Dashboard",
            "Architecture Diagram",
            "Business Report Cover",
            "Presentation Visual",
            "Research Infographic"
        ])
        
        generate = st.button("Generate Image")
        
    with col2:
        if generate:
            if not prompt:
                st.warning("Please enter a prompt.")
            else:
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                status_text.text("Connecting to Image generation service...")
                progress_bar.progress(25)
                
                enhanced_prompt = f"{prompt}. Category: {category}. Style: High quality, modern, professional, enterprise software aesthetic, dark mode compatible."
                
                status_text.text("Generating image (this may take a moment)...")
                progress_bar.progress(50)
                
                image_url, error = engine.generate_image(enhanced_prompt)
                
                if error:
                    st.error(error)
                    progress_bar.empty()
                    status_text.empty()
                else:
                    status_text.text("Downloading image...")
                    progress_bar.progress(80)
                    
                    filename = f"generated_{category.replace(' ', '_').lower()}_{st.session_state['user_id']}.png"
                    local_path = save_image(image_url, filename)
                    
                    progress_bar.progress(100)
                    status_text.text("Done!")
                    
                    st.markdown("<div class='glass-card'><h3>Result</h3></div>", unsafe_allow_html=True)
                    st.image(image_url, caption=f"Generated {category}")
                    
                    if local_path:
                        with open(local_path, "rb") as file:
                            st.download_button(
                                label="Download Image",
                                data=file,
                                file_name=filename,
                                mime="image/png"
                            )
