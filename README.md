# InsightForge AI

InsightForge AI is a complete enterprise-level Generative AI SaaS application.

## Features
- **Dark Neon UI & Glassmorphism**: Stunning visual aesthetics for a premium feel.
- **Multi-LLM Integration**: Seamless routing between OpenAI GPT, Claude 3, and Google Gemini.
- **AI PDF Research Assistant**: Advanced RAG pipeline for chatting with multiple documents.
- **Dataset Intelligence**: Upload datasets, auto-generate interactive Plotly dashboards, and get AI insights.
- **Business Intelligence**: Generate SWOT analyses, market reports, and competitor intelligence.
- **Sentiment Analysis**: NLP-powered sentiment scoring and emotion detection.
- **AI Image Studio**: Professional asset generation using DALL-E 3.
- **AI Presentation Generator**: Automated slide outlines and content.

## Setup Instructions

### 1. Create a Virtual Environment (Optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Add your API keys to the `.env` file:
```
OPENAI_API_KEY=your_key
CLAUDE_API_KEY=your_key
GEMINI_API_KEY=your_key
```

### 4. Run the Application
```bash
streamlit run app.py
```

## Deployment
This application is fully compatible with Streamlit Community Cloud.
Simply connect your GitHub repository and set the environment variables via the Streamlit dashboard secrets management.
