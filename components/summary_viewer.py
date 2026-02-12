"""Document summarization (NLP-only extractive summarizer)

This module implements a lightweight extractive summarizer (no transformers,
no external APIs). It uses NLTK for sentence/word tokenization and a
frequency-based scoring algorithm (similar in spirit to TextRank but much
lighter). The highest-scoring sentences are returned in their original order.
"""

import heapq
import re
import streamlit as st

try:
    import nltk
    from nltk.corpus import stopwords
    from nltk.tokenize import sent_tokenize, word_tokenize
except Exception:
    nltk = None


def _ensure_nltk():
    """Download NLTK resources if not available."""
    global nltk
    if nltk is None:
        try:
            import nltk as _nltk
            nltk = _nltk
        except Exception:
            return False

    try:
        stopwords.words('english')
    except Exception:
        nltk.download('punkt')
        nltk.download('stopwords')
    return True


def generate_summary(text, summary_type="Extractive", length=3):
    """
    Generate a summary of the text using extractive NLP methods.

    Args:
        text (str): Document text to summarize
        summary_type (str): Only 'Extractive' supported (placeholder for API compatibility)
        length (int): Number of sentences in the summary (1-10)

    Returns:
        str: Generated summary
    """
    if not text:
        return "No text provided."

    # Prefer extractive-only summarization (no transformers)
    return generate_extractive_summary(text, length)


def generate_extractive_summary(text, num_sentences=3):
    """Extractive summarization via word-frequency scoring.

    Steps:
    - Tokenize sentences
    - Tokenize words, remove stopwords/punctuation
    - Compute word frequencies and normalize
    - Score sentences by sum of word frequencies for words they contain
    - Return top N sentences in the original document order
    """
    if not _ensure_nltk():
        # Fallback: simple first-N-sentences behaviour
        sentences = [s.strip() for s in re.split(r'[\n\.]+', text) if s.strip()]
        return '. '.join(sentences[:max(1, num_sentences)]) + '.'

    sents = sent_tokenize(text)
    if not sents:
        return ""

    # Build word frequency table
    stop_words = set(stopwords.words('english'))
    word_frequencies = {}
    for sent in sents:
        words = word_tokenize(sent.lower())
        for w in words:
            if re.match(r'^[a-zA-Z]+$', w) and w not in stop_words:
                word_frequencies[w] = word_frequencies.get(w, 0) + 1

    if not word_frequencies:
        return ' '.join(sents[:max(1, num_sentences)]) + '.'

    # Normalize frequencies
    max_freq = max(word_frequencies.values())
    for w in word_frequencies:
        word_frequencies[w] /= max_freq

    # Score sentences
    sentence_scores = {}
    for i, sent in enumerate(sents):
        words = word_tokenize(sent.lower())
        score = 0
        for w in words:
            if w in word_frequencies:
                score += word_frequencies[w]
        if score > 0:
            sentence_scores[i] = score

    # Pick top sentences by score
    n = min(num_sentences, len(sents))
    top_idxs = heapq.nlargest(n, sentence_scores, key=sentence_scores.get) if sentence_scores else list(range(n))
    top_idxs_sorted = sorted(top_idxs)

    summary_sentences = [sents[i] for i in top_idxs_sorted]
    summary = ' '.join(summary_sentences)
    if not summary.endswith('.'):
        summary = summary + '.'
    return summary
