import streamlit as st
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from components.animations import gradient_text, apply_dark_mode_css

st.set_page_config(page_title="Compare", page_icon="⚔️", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
apply_dark_mode_css()

gradient_text("⚔️ Compare Summaries", "#6366f1", "#8b5cf6")

st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(99, 102, 241, 0.2);
    margin-bottom: 30px;
">
    <p style="color: #64748b; margin: 0; line-height: 1.6;">
    Compare different summarization methods and algorithms to find the best fit for your content. 
    Analyze quality metrics side-by-side to make informed decisions.
    </p>
</div>
""", unsafe_allow_html=True)

if not st.session_state.get("document"):
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%);
        border-radius: 12px;
        border-left: 4px solid #ef4444;
        padding: 20px;
    ">
        <h4 style="color: #7f1d1d; margin: 0;">⚠️ No Text Loaded</h4>
        <p style="color: #991b1b; margin: 8px 0 0 0;">
        Please upload text first in the <strong>Upload</strong> section.
        </p>
    </div>
    """, unsafe_allow_html=True)
else:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        algo1 = st.selectbox("Method 1", ["Abstractive", "Extractive", "Hybrid"], label_visibility="collapsed")
    with col2:
        algo2 = st.selectbox("Method 2", ["Extractive", "Abstractive", "Hybrid"], label_visibility="collapsed")
    with col3:
        algo3 = st.selectbox("Method 3", ["Hybrid", "Abstractive", "Extractive"], label_visibility="collapsed")
    with col4:
        length = st.slider("Summary Length", 1, 5, 3, label_visibility="collapsed")
    
    if st.button("🚀 Compare Methods", type="primary", use_container_width=True):
        st.session_state.comparison_done = True
    
    if st.session_state.get("comparison_done"):
        st.markdown("---")
        st.subheader("📊 Comparison Results")
        
        # Create three columns for comparison
        col1, col2, col3 = st.columns(3)
        
        summaries = {
            algo1: f"Summary using {algo1} method. This is a condensed version of the original text that captures the main ideas and key points.",
            algo2: f"Summary using {algo2} method. This approach extracts the most important sentences from the original document.",
            algo3: f"Summary using {algo3} method. This combines different techniques for optimal results."
        }
        
        metrics = {
            algo1: {"rouge": "0.45", "compression": "78%", "coherence": "8.5/10"},
            algo2: {"rouge": "0.52", "compression": "82%", "coherence": "7.8/10"},
            algo3: {"rouge": "0.48", "compression": "80%", "coherence": "8.8/10"}
        }
        
        columns = [col1, col2, col3]
        algos = [algo1, algo2, algo3]
        colors = ["#6366f1", "#8b5cf6", "#ec4899"]
        
        for col, algo, color in zip(columns, algos, colors):
            with col:
                st.markdown(f"""
                <div style="
                    background: white;
                    border-radius: 12px;
                    padding: 20px;
                    border: 2px solid {color}20;
                    border-top: 4px solid {color};
                ">
                    <h4 style="color: {color}; margin: 0 0 12px 0;">{algo}</h4>
                    <div style="color: #64748b; line-height: 1.6; margin-bottom: 16px;">
                    {summaries[algo]}
                    </div>
                    <div style="background: #f8fafc; border-radius: 8px; padding: 12px; margin-top: 12px;">
                        <small style="color: #64748b;"><strong>ROUGE Score:</strong> {metrics[algo]['rouge']}</small><br>
                        <small style="color: #64748b;"><strong>Compression:</strong> {metrics[algo]['compression']}</small><br>
                        <small style="color: #64748b;"><strong>Coherence:</strong> {metrics[algo]['coherence']}</small>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.subheader("📈 Quality Metrics Comparison")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>ROUGE Score</p>", unsafe_allow_html=True)
            st.markdown("""
            <div style="display: flex; gap: 12px; align-items: center;">
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 45%; height: 100%; background: #6366f1; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 1: 0.45</small>
                </div>
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 52%; height: 100%; background: #8b5cf6; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 2: 0.52</small>
                </div>
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 48%; height: 100%; background: #ec4899; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 3: 0.48</small>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>Compression Ratio</p>", unsafe_allow_html=True)
            st.markdown("""
            <div style="display: flex; gap: 12px; align-items: center;">
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 78%; height: 100%; background: #6366f1; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 1: 78%</small>
                </div>
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 82%; height: 100%; background: #8b5cf6; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 2: 82%</small>
                </div>
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 80%; height: 100%; background: #ec4899; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 3: 80%</small>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>Coherence Score</p>", unsafe_allow_html=True)
            st.markdown("""
            <div style="display: flex; gap: 12px; align-items: center;">
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 85%; height: 100%; background: #6366f1; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 1: 8.5</small>
                </div>
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 78%; height: 100%; background: #8b5cf6; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 2: 7.8</small>
                </div>
                <div style="flex: 1;">
                    <div style="background: #e2e8f0; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 6px;">
                        <div style="width: 88%; height: 100%; background: #ec4899; border-radius: 4px;"></div>
                    </div>
                    <small style="color: #64748b;">Method 3: 8.8</small>
                </div>
            </div>
            """, unsafe_allow_html=True)
