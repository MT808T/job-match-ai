import os
from pypdf import PdfReader

def extract_text_from_pdf(filepath):
    """
    Extracts text from a PDF file.
    """
    try:
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return ""

def read_text_file(filepath):
    """
    Reads content from a text file.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read().strip()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return ""

def get_pdf_files(directory):
    """
    Returns a list of PDF file paths in the given directory.
    """
    pdf_files = []
    if not os.path.exists(directory):
        return pdf_files
    
    for filename in os.listdir(directory):
        if filename.lower().endswith('.pdf'):
            pdf_files.append(os.path.join(directory, filename))
    return pdf_files
