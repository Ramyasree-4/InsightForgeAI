import os
import google.generativeai as genai
import streamlit as st

class AIEngine:
    def __init__(self):
        # Only use Google Gemini going forward
        self.gemini_key = os.getenv("GOOGLE_API_KEY")
        if self.gemini_key:
            try:
                genai.configure(api_key=self.gemini_key)
            except Exception:
                # configuration may fail in some environments; handle at call time
                pass

        self.model = "gemini-2.5-flash"

    def generate_gemini(self, prompt, temperature=0.2, max_output_tokens=1024):
        """Generate text using Google Gemini. Returns a friendly fallback on error."""
        if not self.gemini_key:
            return "Gemini API key not configured. Please set GOOGLE_API_KEY in Settings or your .env." 
        try:
            # Use google.generativeai simple generate call
            response = genai.generate(model=self.model, prompt=prompt, temperature=temperature, max_output_tokens=max_output_tokens)
            # response may be structured; attempt to extract text
            if hasattr(response, 'text'):
                return response.text
            # fallback for different response shapes
            if isinstance(response, dict):
                # common key
                return response.get('output', '') or response.get('content', '') or str(response)
            return str(response)
        except Exception as e:
            # Friendly fallback demo response
            demo = (
                "(Gemini unavailable) Demo response: "
                "I'm currently unable to reach Gemini. Here's a short example reply you can use to continue testing. "
                "Ask me to regenerate when the API is available."
            )
            return f"Gemini Error: {e}\n\n{demo}"

    def generate_image(self, prompt):
        """Image generation is not available in this Gemini-only migration. Return friendly error."""
        return None, "Image generation is disabled in this Gemini-only version. Configure an image API or use local assets."

# Singleton instance for easy import
engine = AIEngine()
