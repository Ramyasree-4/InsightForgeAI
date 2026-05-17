import os
from openai import OpenAI
import anthropic
import google.generativeai as genai
import streamlit as st

class AIEngine:
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
        self.claude_key = os.getenv("ANTHROPIC_API_KEY")
        self.gemini_key = os.getenv("GOOGLE_API_KEY")
        
        self.openai_client = OpenAI(api_key=self.openai_key) if self.openai_key else None
        self.claude_client = anthropic.Anthropic(api_key=self.claude_key) if self.claude_key else None
        
        if self.gemini_key:
            genai.configure(api_key=self.gemini_key)
            self.gemini_model = genai.GenerativeModel('gemini-flash-latest')
        else:
            self.gemini_model = None

    def generate_openai(self, prompt, system_prompt="You are a helpful business intelligence assistant."):
        if not self.openai_client:
            return "OpenAI API key not configured."
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"OpenAI Error: {str(e)}"

    def generate_claude(self, prompt, system_prompt="You are an expert research assistant."):
        if not self.claude_client:
            return "Claude API key not configured."
        try:
            response = self.claude_client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=1000,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return response.content[0].text
        except Exception as e:
            return f"Claude Error: {str(e)}"

    def generate_gemini(self, prompt):
        if not self.gemini_model:
            return "Gemini API key not configured."
        try:
            response = self.gemini_model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Gemini Error: {str(e)}"
            
    def generate_image(self, prompt):
        if not self.openai_client:
            return None, "OpenAI API key not configured."
        try:
            response = self.openai_client.images.generate(
                model="dall-e-2",
                prompt=prompt,
                size="1024x1024",
                n=1,
            )
            return response.data[0].url, None
        except Exception as e:
            return None, f"Image Generation Error: {str(e)}"

# Singleton instance for easy import
engine = AIEngine()
