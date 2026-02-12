"""Data visualization components"""
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


def create_topic_chart(text, num_topics=5, algo_type="LDA"):
    """
    Create a topic distribution chart
    
    Args:
        text (str): Document text
        num_topics (int): Number of topics
        algo_type (str): Algorithm type (LDA, NMF, LSA)
        
    Returns:
        plotly figure: Topic distribution chart
    """
    
    # Sample data for demonstration
    topics = [f"Topic {i+1}" for i in range(num_topics)]
    percentages = [100 / num_topics] * num_topics
    
    fig = go.Figure(data=[
        go.Bar(x=topics, y=percentages, marker=dict(color='rgb(55, 83, 109)'))
    ])
    
    fig.update_layout(
        title="Topic Distribution",
        xaxis_title="Topics",
        yaxis_title="Percentage (%)",
        hovermode='x unified',
        showlegend=False
    )
    
    return fig


def create_sentiment_chart():
    """
    Create a sentiment distribution chart
    
    Returns:
        plotly figure: Sentiment chart
    """
    
    sentiments = ['Positive', 'Neutral', 'Negative']
    values = [65, 25, 10]
    colors = ['rgb(50, 200, 50)', 'rgb(200, 200, 50)', 'rgb(200, 50, 50)']
    
    fig = go.Figure(data=[
        go.Pie(labels=sentiments, values=values, marker=dict(colors=colors))
    ])
    
    fig.update_layout(
        title="Sentiment Distribution",
        height=500
    )
    
    return fig


def create_word_frequency_chart(text, top_n=10):
    """
    Create a word frequency chart
    
    Args:
        text (str): Document text
        top_n (int): Number of top words to show
        
    Returns:
        plotly figure: Word frequency chart
    """
    
    from collections import Counter
    import re
    
    words = re.findall(r'\b[a-z]+\b', text.lower())
    stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at'}
    
    filtered_words = [w for w in words if w not in stopwords]
    word_freq = Counter(filtered_words).most_common(top_n)
    
    words_list, freqs = zip(*word_freq) if word_freq else ([], [])
    
    fig = go.Figure(data=[
        go.Bar(x=freqs, y=words_list, orientation='h', marker=dict(color='rgb(55, 83, 109)'))
    ])
    
    fig.update_layout(
        title="Top Words Frequency",
        xaxis_title="Frequency",
        yaxis_title="Words",
        height=400
    )
    
    return fig
