# InsightForge AI (Gemini-only)

InsightForge AI is a Streamlit application that uses Google Gemini as the sole LLM backend.

## Features
- Dark Neon UI & Glassmorphism
- Google Gemini integration (single LLM)
- AI PDF Research Assistant (RAG)
- Dataset Intelligence and interactive dashboards
- Business Intelligence report generator
- Sentiment Analysis
- AI Presentation Generator
- AI Image Studio (local/image features)

## Setup
1. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
# On macOS/Linux
source venv/bin/activate
# On Windows
venv\Scripts\activate
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Configure environment variables:
```bash
cp .env.example .env
# edit .env and set:
# GOOGLE_API_KEY=your_google_api_key
```

4. Run locally:
```bash
streamlit run app.py
```

## Streamlit Cloud / Deployment
- Add `GOOGLE_API_KEY` to your app secrets in the Streamlit dashboard (Settings → Secrets) using TOML:
```toml
GOOGLE_API_KEY="your_google_key"
```

## Notes
- If `GOOGLE_API_KEY` is missing, the app shows friendly Streamlit errors and modules provide demo fallback responses when Gemini is unavailable.
- Do not commit your `.env` file to version control.
