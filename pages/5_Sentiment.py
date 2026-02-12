import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from components.charts import create_sentiment_chart
from components.animations import gradient_text

st.set_page_config(page_title="Sentiment", page_icon="😊", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
from components.animations import apply_dark_mode_css
apply_dark_mode_css()

gradient_text("😊 Sentiment Analysis", "#6366f1", "#8b5cf6")

if not st.session_state.get("document"):
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%);
        border-radius: 12px;
        border-left: 4px solid #ef4444;
        padding: 20px;
    ">
        <h4 style="color: #7f1d1d; margin: 0;">⚠️ No Document Loaded</h4>
        <p style="color: #991b1b; margin: 8px 0 0 0;">
        Please upload a document first in the <strong>Upload</strong> section.
        </p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%);
        border-radius: 12px;
        padding: 20px;
        border: 1px solid rgba(99, 102, 241, 0.2);
        margin-bottom: 30px;
    ">
        <p style="color: #64748b; margin: 0; line-height: 1.6;">
        Analyze the emotional tone and sentiment of your document. Get insights into positive, negative, 
        and neutral sentiments expressed throughout the text.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>📊 Analysis Level</p>", unsafe_allow_html=True)
        analysis_level = st.radio(
            "Analysis Level:",
            ["Document", "Paragraph", "Sentence"],
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🤖 Model</p>", unsafe_allow_html=True)
        sentiment_model = st.selectbox(
            "Model",
            ["VADER", "TextBlob", "Transformer"],
            label_visibility="collapsed"
        )
    
    with col3:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>⚙️ Options</p>", unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            show_scores = st.checkbox("Show Scores", value=True)
        with col_b:
            show_emotions = st.checkbox("Emotions", value=True)
    
    st.markdown("---")
    
    if st.button("🚀 Analyze Sentiment", type="primary", use_container_width=True):
        with st.spinner("⏳ Analyzing sentiment..."):
            st.session_state.sentiment_analyzed = True
    
    # Display sentiment analysis if analyzed
    if st.session_state.get("sentiment_analyzed"):
        st.markdown("---")
        
        st.subheader("✨ Overall Sentiment")
        
        # Overall statistics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(16, 185, 129, 0.05) 100%);
                border-radius: 12px;
                padding: 24px;
                border: 1px solid rgba(16, 185, 129, 0.2);
                text-align: center;
                animation: scaleIn 0.6s ease-out;
            ">
                <div style="color: #64748b; font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">Positive</div>
                <div style="color: #10b981; font-size: 2.5rem; font-weight: 800; margin-top: 8px;">65%</div>
                <div style="color: #10b981; font-size: 0.85rem; margin-top: 8px;">↑ +5%</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, rgba(245, 158, 11, 0.15) 0%, rgba(245, 158, 11, 0.05) 100%);
                border-radius: 12px;
                padding: 24px;
                border: 1px solid rgba(245, 158, 11, 0.2);
                text-align: center;
                animation: scaleIn 0.6s ease-out 0.1s backwards;
            ">
                <div style="color: #64748b; font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">Neutral</div>
                <div style="color: #f59e0b; font-size: 2.5rem; font-weight: 800; margin-top: 8px;">25%</div>
                <div style="color: #f59e0b; font-size: 0.85rem; margin-top: 8px;">→ -2%</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, rgba(239, 68, 68, 0.15) 0%, rgba(239, 68, 68, 0.05) 100%);
                border-radius: 12px;
                padding: 24px;
                border: 1px solid rgba(239, 68, 68, 0.2);
                text-align: center;
                animation: scaleIn 0.6s ease-out 0.2s backwards;
            ">
                <div style="color: #64748b; font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">Negative</div>
                <div style="color: #ef4444; font-size: 2.5rem; font-weight: 800; margin-top: 8px;">10%</div>
                <div style="color: #ef4444; font-size: 0.85rem; margin-top: 8px;">↓ -3%</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Sentiment distribution chart
        st.subheader("📈 Sentiment Distribution")
        chart = create_sentiment_chart()
        st.plotly_chart(chart, use_container_width=True)
        
        st.markdown("---")
        
        # Detailed sentiment by segment
        st.subheader(f"📋 Sentiment by {analysis_level}")
        
        sample_data = {
            "Segment": [
                "This is an amazing document with great insights",
                "The information provided is useful and well-structured",
                "However, some parts could be improved",
                "Overall, the content is very informative",
                "The writing style is engaging and clear"
            ],
            "Sentiment": ["😊 Positive", "😊 Positive", "😐 Neutral", "😊 Positive", "😊 Positive"],
            "Score": [0.92, 0.78, 0.45, 0.85, 0.88]
        }
        
        # Display with custom styling
        st.markdown("<div style='margin-top: 20px;'>", unsafe_allow_html=True)
        for idx, (segment, sentiment, score) in enumerate(zip(sample_data["Segment"], sample_data["Sentiment"], sample_data["Score"])):
            color_map = {
                "😊 Positive": "#10b981",
                "😐 Neutral": "#f59e0b",
                "😞 Negative": "#ef4444"
            }
            color = color_map.get(sentiment, "#6366f1")
            
            st.markdown(f"""
            <div style="
                background: white;
                border-radius: 10px;
                padding: 16px;
                margin-bottom: 12px;
                border-left: 4px solid {color};
                border: 1px solid #e2e8f0;
                border-left: 4px solid {color};
            ">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="flex: 1;">
                        <p style="color: #1e293b; margin: 0; font-size: 0.95rem;">{segment}</p>
                        <div style="margin-top: 8px; display: flex; align-items: center; gap: 8px;">
                            <span style="color: {color}; font-weight: 600; font-size: 0.85rem;">{sentiment}</span>
                            <div style="
                                background: #e2e8f0;
                                height: 6px;
                                width: 100px;
                                border-radius: 3px;
                                overflow: hidden;
                            ">
                                <div style="
                                    width: {score*100}%;
                                    height: 100%;
                                    background: {color};
                                    border-radius: 3px;
                                "></div>
                            </div>
                            <span style="color: {color}; font-weight: 600; font-size: 0.85rem;">{score*100:.0f}%</span>
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Action buttons
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.button("🔄 Regenerate", use_container_width=True)
        
        with col2:
            st.button("📥 Download Report", use_container_width=True)
        
        with col3:
            st.button("📊 Export CSV", use_container_width=True)

