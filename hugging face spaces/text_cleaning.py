"""
Text cleaning module for Marathi text.
Keeps only Devanagari characters, digits, and selected punctuation.
"""
import re


def clean_marathi_text(text):
    """
    Clean Marathi text by keeping only Devanagari characters, digits, and selected punctuation.
    
    Args:
        text: Input text string
        
    Returns:
        Cleaned text string
    """
    # Keep only Devanagari (U+0900–U+097F) + digits (U+0966–U+096F) + chosen punctuation
    allowed_pattern = r"[^०-९\u0900-\u097F\s\.\,\!\?\:\;\-'"'"'"'"'"'"…₹]"

    # Remove unwanted characters
    cleaned = re.sub(allowed_pattern, '', text)

    # Normalize whitespace (optional)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()

    return cleaned

