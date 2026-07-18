# AI Language Translator

## Overview

This project is a Streamlit web application that translates text into different languages using the Google Gemini API and converts the translated text into speech using Google Text-to-Speech (gTTS).

## Features

* Enter text for translation
* Upload TXT, PDF, CSV, or Excel files
* Translate text into multiple languages
* Convert translated text to speech
* Play generated audio
* Download the audio as an MP3 file

## Technologies Used

* Python 3
* Streamlit
* Google Gemini API
* gTTS
* pandas
* PyPDF2
* openpyxl

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the required packages:

```
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add:

```
GEMINI_API_KEY=your_api_key
```

5. Run the application:

```
streamlit run app.py
```

## Project Structure

* `app.py` - Main Streamlit application
* `translator.py` - Gemini translation logic
* `speech.py` - Text-to-Speech generation
* `file_reader.py` - File reading and text extraction

## Limitations

* Requires an internet connection.
* Requires a valid Gemini API key.
* Supports TXT, PDF, CSV, and Excel files.

## Future Improvements

* Support more languages.
* Better UI design.
* Multiple voice options.
* Drag-and-drop enhancements.
