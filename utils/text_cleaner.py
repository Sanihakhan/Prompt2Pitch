# utils/text_cleaner.py

import re

def clean_text(text):
    # Remove extra whitespaces, tabs, and line breaks
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text
