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
To securely manage API keys, the project uses `python-dotenv`.

1. Copy the example environment file:
```bash
cp .env.example .env
```
2. Open `.env` and add your API keys:
```
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
```
**Note:** Never commit the `.env` file to version control. It is already added to `.gitignore`.

### 4. Run the Application
```bash
streamlit run app.py
```

## Deployment
This application is fully compatible with Streamlit Community Cloud.
1. Connect your GitHub repository.
2. In the Streamlit dashboard, go to the app's **Settings** > **Secrets**.
3. Add your API keys securely using the TOML format:
```toml
OPENAI_API_KEY="your_openai_key"
ANTHROPIC_API_KEY="your_anthropic_key"
GOOGLE_API_KEY="your_google_key"
```
