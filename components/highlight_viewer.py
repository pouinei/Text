"""Keyword extraction and highlighting"""
import streamlit as st
from collections import Counter
import re


def extract_keywords(text, num_keywords=15, keyword_type="All"):
    """
    Extract keywords from text
    
    Args:
        text (str): Document text
        num_keywords (int): Number of keywords to extract
        keyword_type (str): Type of keywords (All, Nouns, Verbs, Adjectives)
        
    Returns:
        list: List of (keyword, score) tuples
    """
    
    if not text:
        return []
    
    # Simple keyword extraction - count word frequencies
    words = re.findall(r'\b[a-z]+\b', text.lower())
    
    # Filter common stopwords
    stopwords = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'been', 'be',
        'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
        'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those'
    }
    
    filtered_words = [w for w in words if w not in stopwords and len(w) > 2]
    word_freq = Counter(filtered_words)
    
    # Get top keywords
    top_keywords = word_freq.most_common(num_keywords)
    
    # Normalize scores to 0-1 range
    if top_keywords:
        max_freq = top_keywords[0][1]
        normalized = [(kw, freq / max_freq) for kw, freq in top_keywords]
        return normalized
    
    return []


def highlight_keywords(text, keywords):
    """
    Highlight keywords in text
    
    Args:
        text (str): Document text
        keywords (list): List of keywords to highlight
        
    Returns:
        str: HTML with highlighted keywords
    """
    highlighted_text = text
    for keyword, _ in keywords:
        # Case-insensitive highlighting
        pattern = re.compile(f'\\b{re.escape(keyword)}\\b', re.IGNORECASE)
        highlighted_text = pattern.sub(
            f'<mark class="kw-highlight">{keyword}</mark>',
            highlighted_text
        )
    
    return highlighted_text
