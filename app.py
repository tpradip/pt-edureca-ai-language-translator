import streamlit as st
from translator import translate_text
from speech import text_to_speech
from file_reader import extract_text

st.set_page_config(
    page_title="AI Language Translator",
)

st.title("AI Language Translator")

st.write(
    "Enter text or upload a file, select a language, then translate and generate speech."
)

text = st.text_area("Enter text")

uploaded_file = st.file_uploader(
    "Or upload a file",
    type=["txt", "pdf", "csv", "xlsx"]
)

language = st.selectbox(
    "Select Language",
    ["Spanish", "French", "German", "Hindi", "Japanese"]
)

language_codes = {
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Japanese": "ja",
}

if uploaded_file:
    text = extract_text(uploaded_file)

if uploaded_file and not text:
    st.error("Could not extract text from the uploaded file.")    

if st.button("Translate"):
    if text and text.strip():
        try:
            translated_text = translate_text(text, language)

            st.subheader("Translated Text")
            st.write(translated_text)

            audio_file = text_to_speech(
                translated_text,
                language_codes[language]
            )

            st.audio(audio_file)

            with open(audio_file, "rb") as file:
                st.download_button(
                    label="Download MP3",
                    data=file,
                    file_name="translated_audio.mp3",
                    mime="audio/mpeg"
                )

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter some text or upload a file.")