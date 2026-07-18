from PyPDF2 import PdfReader
import pandas as pd


def extract_text(uploaded_file):
    file_type = uploaded_file.name.split(".")[-1].lower()

    if file_type == "txt":
        return uploaded_file.read().decode("utf-8")

    elif file_type == "pdf":
        reader = PdfReader(uploaded_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    elif file_type == "csv":
        df = pd.read_csv(uploaded_file)
        return df.to_string(index=False)

    elif file_type == "xlsx":
        df = pd.read_excel(uploaded_file)
        return df.to_string(index=False)

    return None