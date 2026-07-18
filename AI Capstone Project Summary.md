# AI Capstone Project Summary

## Objective

Develop a **Streamlit web application** that allows users to:

* Enter text or upload a supported document.
* Translate the content into a selected language using the **Google Gemini API**.
* Convert the translated text into speech using **Google Text-to-Speech (gTTS)**.
* Play and download the generated MP3 audio.

This project is being built to satisfy the capstone requirements while keeping the implementation simple, clean, and easy to understand.

---

# Project Philosophy

We agreed on the following principles:

* Build only what is required by the assignment.
* Avoid unnecessary features or over-engineering.
* Understand each component before moving to the next.
* Complete the project efficiently (approximately 7–8 hours of focused work).
* Keep documentation clean and reusable.

---

# Technology Stack

* Python 3.14
* Streamlit
* Google Gemini API
* gTTS (Google Text-to-Speech)
* pandas
* PyPDF2
* openpyxl
* Git & GitHub

---

# Planned Application Workflow

```text
User
   │
   ├── Enter Text
   │
   └── Upload File (TXT / PDF / CSV / Excel)
                │
                ▼
         Extract Text
                │
                ▼
      Google Gemini Translation
                │
                ▼
        Translated Text
                │
                ▼
      Google Text-to-Speech
                │
                ▼
          Generate MP3
                │
                ▼
 Display Translation + Play Audio + Download MP3
```

---

# Planned Project Structure

```text
ai-language-translator/

├── app.py
├── translator.py
├── speech.py
├── file_reader.py
├── requirements.txt
├── README.md
├── .gitignore
├── uploads/
├── output/
└── venv/
```

---

# Development Plan

## Milestone 1 — Environment Setup ✅

Completed:

* Verified Python installation.
* Standardized on Homebrew Python.
* Verified `python3` and `pip3`.
* Created project folder.
* Created virtual environment.
* Activated virtual environment.

Remaining (if not already done):

* Install project dependencies.
* Generate `requirements.txt`.
* Initialize Git.
* Create project structure.

---

## Milestone 2 — Build Streamlit UI

Build a simple interface containing:

* Application title
* Text area
* File uploader
* Language dropdown
* Translate button
* Output section

---

## Milestone 3 — Gemini Translation

* Generate Gemini API key.
* Connect to Gemini API.
* Translate user-entered text.
* Display translated output.

---

## Milestone 4 — Text-to-Speech

* Convert translated text into speech.
* Generate MP3.
* Play audio.
* Download audio.

---

## Milestone 5 — File Upload

Support:

* TXT
* PDF
* CSV
* Excel

Extract text and send it to Gemini for translation.

---

## Milestone 6 — Polish

Add:

* Input validation
* Error handling
* Friendly user messages
* Minor UI improvements

---

## Milestone 7 — Documentation

Prepare:

* README
* Setup instructions
* Architecture overview
* Limitations
* Future improvements
* Final ZIP package

---

# Estimated Timeline

| Milestone          | Estimated Time |
| ------------------ | -------------- |
| Environment Setup  | ~1 hour        |
| Streamlit UI       | ~1 hour        |
| Gemini Integration | ~1.5 hours     |
| Text-to-Speech     | ~45 minutes    |
| File Upload        | ~1.5 hours     |
| Testing & Polish   | ~1 hour        |
| Documentation      | ~1 hour        |

Estimated total: **7–8 hours**

---

# What We Completed Before Starting Development

* Cleaned up the Python development environment.
* Confirmed Homebrew Python is the active Python installation.
* Standardized on using `python3` for creating virtual environments.
* Established a reusable Python Project Setup Guide for future projects.

---

# Working Rules

* One milestone at a time.
* Test after each milestone.
* Keep the code simple.
* Do not add features that are not required.
* Focus on completing the assignment successfully.

---

# Current Status

**Completed**

* Project planning
* Architecture planning
* Technology selection
* Development roadmap
* Python environment setup

**Next Step**

Finish Milestone 1 by:

1. Installing the required Python packages.
2. Creating `requirements.txt`.
3. Initializing Git.
4. Creating the initial project structure.

Then begin building the Streamlit user interface.
