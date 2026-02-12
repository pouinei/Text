"""Advanced text analysis and quality metrics"""
import streamlit as st
from collections import Counter
import re


def calculate_flesch_kincaid(text):
    """
    Calculate Flesch-Kincaid Grade Level
    Higher score = more difficult to read
    
    Args:
        text (str): Text to analyze
        
    Returns:
        float: Grade level (0-16+)
    """
    words = len(text.split())
    sentences = len(re.split(r'[.!?]+', text))
    syllables = count_syllables(text)
    
    if words == 0 or sentences == 0:
        return 0
    
    score = (0.39 * (words / sentences)) + (11.8 * (syllables / words)) - 15.59
    return max(0, score)


def count_syllables(text):
    """Estimate syllable count"""
    syllable_count = 0
    vowels = 'aeiouAEIOU'
    previous_was_vowel = False
    
    for char in text:
        is_vowel = char in vowels
        if is_vowel and not previous_was_vowel:
            syllable_count += 1
        previous_was_vowel = is_vowel
    
    return max(1, syllable_count)


def calculate_readability_score(text):
    """
    Calculate overall readability score (0-10)
    
    Args:
        text (str): Text to analyze
        
    Returns:
        float: Readability score (0-10)
    """
    fk_grade = calculate_flesch_kincaid(text)
    
    # Convert to 0-10 scale
    score = max(0, 10 - (fk_grade / 1.6))
    
    return min(10, score)


def calculate_content_complexity(text):
    """
    Calculate content complexity based on vocabulary and structure
    
    Args:
        text (str): Text to analyze
        
    Returns:
        float: Complexity score (0-10)
    """
    words = text.split()
    unique_words = len(set(word.lower() for word in words))
    
    if len(words) == 0:
        return 0
    
    # Type-token ratio
    ttr = unique_words / len(words)
    
    # Average word length
    avg_word_length = sum(len(w) for w in words) / len(words)
    
    # Calculate complexity
    complexity = (ttr * 5) + (avg_word_length / 2)
    
    return min(10, complexity)


def calculate_vocabulary_richness(text):
    """
    Calculate vocabulary diversity and richness
    
    Args:
        text (str): Text to analyze
        
    Returns:
        float: Vocabulary richness score (0-10)
    """
    words = text.lower().split()
    unique_words = set(words)
    
    if len(words) == 0:
        return 0
    
    # Type-token ratio normalized
    ttr = len(unique_words) / len(words)
    
    # Vocabulary richness (0-10 scale)
    richness = ttr * 10
    
    return min(10, richness)


def get_compression_stats(original_text, summary_text):
    """
    Calculate compression statistics
    
    Args:
        original_text (str): Original text
        summary_text (str): Summarized text
        
    Returns:
        dict: Compression statistics
    """
    original_words = len(original_text.split())
    summary_words = len(summary_text.split())
    
    original_chars = len(original_text)
    summary_chars = len(summary_text)
    
    word_compression = ((original_words - summary_words) / original_words * 100) if original_words > 0 else 0
    char_compression = ((original_chars - summary_chars) / original_chars * 100) if original_chars > 0 else 0
    
    return {
        'original_words': original_words,
        'summary_words': summary_words,
        'words_removed': original_words - summary_words,
        'word_compression_ratio': word_compression,
        'original_chars': original_chars,
        'summary_chars': summary_chars,
        'char_compression_ratio': char_compression,
        'information_retention': min(100, (summary_words / original_words * 100) if original_words > 0 else 0)
    }


def calculate_rouge_score(reference_summary, generated_summary):
    """
    Calculate simplified ROUGE-1 score
    
    Args:
        reference_summary (str): Reference summary
        generated_summary (str): Generated summary
        
    Returns:
        float: ROUGE-1 score (0-1)
    """
    ref_words = set(reference_summary.lower().split())
    gen_words = set(generated_summary.lower().split())
    
    if len(ref_words) == 0:
        return 0
    
    overlap = len(ref_words & gen_words)
    recall = overlap / len(ref_words)
    
    return recall


def calculate_coherence_score(text):
    """
    Calculate text coherence score
    
    Args:
        text (str): Text to analyze
        
    Returns:
        float: Coherence score (0-10)
    """
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    
    if len(sentences) < 2:
        return 8.0
    
    # Simple coherence: based on word overlap between consecutive sentences
    overlap_scores = []
    
    for i in range(len(sentences) - 1):
        words1 = set(sentences[i].lower().split())
        words2 = set(sentences[i + 1].lower().split())
        
        if len(words1) == 0 or len(words2) == 0:
            overlap = 0
        else:
            overlap = len(words1 & words2) / max(len(words1), len(words2))
        
        overlap_scores.append(overlap)
    
    # Average overlap to coherence (0-10 scale)
    avg_overlap = sum(overlap_scores) / len(overlap_scores) if overlap_scores else 0
    coherence = avg_overlap * 10
    
    return min(10, coherence)


def estimate_reading_time(text, wpm=200):
    """
    Estimate reading time in minutes
    
    Args:
        text (str): Text to analyze
        wpm (int): Words per minute (default 200)
        
    Returns:
        int: Estimated reading time in minutes
    """
    word_count = len(text.split())
    minutes = max(1, round(word_count / wpm))
    
    return minutes


def get_sentiment_indicators(text):
    """
    Get simple sentiment indicators
    
    Args:
        text (str): Text to analyze
        
    Returns:
        dict: Sentiment indicators
    """
    positive_words = {'good', 'great', 'excellent', 'amazing', 'wonderful', 'positive', 'success', 'better'}
    negative_words = {'bad', 'poor', 'terrible', 'awful', 'negative', 'failure', 'worse', 'problem'}
    
    words = text.lower().split()
    
    positive_count = sum(1 for w in words if w in positive_words)
    negative_count = sum(1 for w in words if w in negative_words)
    
    total = positive_count + negative_count
    
    if total == 0:
        sentiment = 'Neutral'
        score = 0.5
    else:
        positive_ratio = positive_count / total
        if positive_ratio > 0.6:
            sentiment = 'Positive'
            score = 0.7 + (positive_ratio - 0.6) * 3
        elif positive_ratio < 0.4:
            sentiment = 'Negative'
            score = 0.3 - (0.4 - positive_ratio) * 3
        else:
            sentiment = 'Neutral'
            score = 0.5
    
    return {
        'sentiment': sentiment,
        'score': min(1, max(0, score)),
        'positive_words': positive_count,
        'negative_words': negative_count
    }
