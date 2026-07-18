from google import genai
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()

api_key = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found.")

client = genai.Client(api_key=api_key)


def translate_text(text, target_language):
    prompt = f"""
    Translate the following text to {target_language}.
    Return only the translated text.

    Text:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt,
    )

    return response.text