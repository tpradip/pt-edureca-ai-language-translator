# Python Project Setup Guide

## 1. Verify Python Installation

Check that Python is installed.

```bash
python3 --version
```

Expected output:

```text
Python 3.10 or newer
```

---

## 2. Verify pip

Check that `pip` is available.

```bash
pip3 --version
```

Expected output:

```text
pip ... (python 3.x)
```

---

## 3. Create a Project Folder

```bash
mkdir <project-name>
cd <project-name>
```

Example:

```bash
mkdir ai-language-translator
cd ai-language-translator
```

---

## 4. Create a Virtual Environment

Create a project-specific virtual environment.

```bash
python3 -m venv venv
```

This creates an isolated Python environment for the project.

---

## 5. Activate the Virtual Environment

### macOS / Linux

```bash
source venv/bin/activate
```

You should see:

```text
(venv)
```

at the beginning of the terminal prompt.

---

## 6. Verify the Active Python

```bash
python --version
```

Expected output:

```text
Python 3.x
```

Once the virtual environment is activated, use:

```text
python
pip
```

instead of:

```text
python3
pip3
```

---

## 7. Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

## 8. Install Project Dependencies

Install the required packages.

Example:

```bash
pip install streamlit google-generativeai gtts pandas openpyxl PyPDF2
```

---

## 9. Save Dependencies

Generate the dependency file.

```bash
pip freeze > requirements.txt
```

This allows anyone to recreate the same environment.

---

## 10. Recommended Project Structure

```text
project-name/
│
├── venv/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── uploads/
└── output/
```

---

## 11. Initialize Git

```bash
git init
```

Create a `.gitignore` file.

Example:

```gitignore
venv/
__pycache__/
*.pyc
.env
output/
```

---

# Daily Workflow

Start working:

```bash
cd <project-name>
source venv/bin/activate
```

Verify:

```bash
python --version
```

Run the application or continue development.

When finished:

```bash
deactivate
```

---

# Best Practices

* Use one virtual environment per project.
* Never commit the `venv` directory to Git.
* Keep `requirements.txt` updated after installing new packages.
* Activate the virtual environment before installing packages or running the application.
* Use `python` and `pip` inside the virtual environment.
* Commit `requirements.txt` whenever project dependencies change.

```
Python/
│
├── 01 - Python Project Setup.md
├── 02 - Virtual Environments.md
├── 03 - Package Management (pip).md
├── 04 - requirements.txt.md
├── 05 - Streamlit.md
├── 06 - Google Gemini API.md
```