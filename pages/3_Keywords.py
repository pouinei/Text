import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from components.highlight_viewer import extract_keywords
from components.animations import gradient_text

st.set_page_config(page_title="Keywords", page_icon="🔑", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
from components.animations import apply_dark_mode_css
apply_dark_mode_css()

gradient_text("🔑 Keyword Extraction", "#6366f1", "#8b5cf6")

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
        Extract the most important keywords and phrases from your document. 
        Adjust the number of keywords and filtering options to refine results.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>📊 Number of Keywords</p>", unsafe_allow_html=True)
        num_keywords = st.slider(
            "Number of Keywords",
            min_value=5,
            max_value=50,
            value=15,
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🏷️ Keyword Type</p>", unsafe_allow_html=True)
        keyword_type = st.selectbox(
            "Keyword Type",
            ["All", "Nouns", "Verbs", "Adjectives"],
            label_visibility="collapsed"
        )
    
    with col3:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🔢 Min Frequency</p>", unsafe_allow_html=True)
        min_freq = st.number_input(
            "Minimum Frequency",
            min_value=1,
            max_value=10,
            value=1,
            label_visibility="collapsed"
        )
    
    st.markdown("---")
    
    if st.button("🚀 Extract Keywords", type="primary", use_container_width=True):
        with st.spinner("⏳ Extracting keywords..."):
            keywords = extract_keywords(
                st.session_state.document,
                num_keywords,
                keyword_type
            )
            
            st.session_state.last_keywords = keywords
    
    # Display keywords if extracted
    if hasattr(st.session_state, 'last_keywords'):
        st.markdown("---")
        
        st.subheader("✨ Extracted Keywords")
        
        keywords = st.session_state.last_keywords
        
        # Display as grid cards
        cols = st.columns(3)
        for idx, (keyword, score) in enumerate(keywords):
            with cols[idx % 3]:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
                    border-radius: 12px;
                    padding: 20px;
                    border: 1px solid rgba(99, 102, 241, 0.2);
                    text-align: center;
                    animation: fadeIn 0.5s ease-out;
                ">
                    <div style="
                        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
                        -webkit-background-clip: text;
                        -webkit-text-fill-color: transparent;
                        background-clip: text;
                        font-weight: 700;
                        font-size: 1.1rem;
                        margin-bottom: 12px;
                    ">{keyword}</div>
                    <div style="
                        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
                        height: 6px;
                        border-radius: 3px;
                        margin-bottom: 12px;
                        overflow: hidden;
                    ">
                        <div style="
                            width: {score * 100}%;
                            height: 100%;
                            background: linear-gradient(90deg, #6366f1 0%, #8b5cf6 100%);
                            border-radius: 3px;
                        "></div>
                    </div>
                    <div style="
                        color: #6366f1;
                        font-weight: 600;
                        font-size: 0.9rem;
                    ">{score*100:.1f}%</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Word cloud-like visualization
        st.subheader("📈 Relevance Chart")
        
        # Create a data structure for visualization
        keyword_names = [kw for kw, _ in keywords[:10]]
        keyword_scores = [score for _, score in keywords[:10]]
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Custom bar chart using markdown
            for i, (kw, score) in enumerate(keywords[:10]):
                st.markdown(f"""
                <div style="margin-bottom: 16px;">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 6px;">
                        <span style="color: #1e293b; font-weight: 500;">{kw}</span>
                        <span style="color: #6366f1; font-weight: 600;">{score*100:.1f}%</span>
                    </div>
                    <div style="
                        background: #e2e8f0;
                        height: 8px;
                        border-radius: 4px;
                        overflow: hidden;
                    ">
                        <div style="
                            width: {score*100}%;
                            height: 100%;
                            background: linear-gradient(90deg, #6366f1 0%, #8b5cf6 100%);
                            border-radius: 4px;
                        "></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(99, 102, 241, 0.05) 100%);
                border-radius: 12px;
                padding: 20px;
                text-align: center;
                border: 1px solid rgba(99, 102, 241, 0.2);
                height: 100%;
            ">
                <div style="color: #64748b; font-size: 0.85rem; font-weight: 600; margin-bottom: 12px;">Total Keywords</div>
                <div style="color: #6366f1; font-size: 2.5rem; font-weight: 800;">{len(keywords)}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Download option
        col1, col2 = st.columns([1, 1])
        
        with col1:
            keywords_text = "\n".join([f"{kw}: {score*100:.1f}%" for kw, score in keywords])
            st.download_button(
                label="📥 Download Keywords",
                data=keywords_text,
                file_name="keywords.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        with col2:
            if st.button("🔄 Regenerate", use_container_width=True):
                st.rerun()

