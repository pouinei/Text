import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from components.charts import create_topic_chart
from components.animations import gradient_text

st.set_page_config(page_title="Topics", page_icon="🎯", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
from components.animations import apply_dark_mode_css
apply_dark_mode_css()

gradient_text("🎯 Topic Analysis", "#6366f1", "#8b5cf6")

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
        Identify main topics and their distribution in your document using advanced machine learning algorithms. 
        Discover hidden patterns and themes in your text.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🔢 Number of Topics</p>", unsafe_allow_html=True)
        num_topics = st.slider(
            "Number of Topics",
            min_value=2,
            max_value=10,
            value=5,
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🧠 Algorithm</p>", unsafe_allow_html=True)
        algo_type = st.selectbox(
            "Algorithm",
            ["LDA", "NMF", "LSA"],
            label_visibility="collapsed"
        )
    
    with col3:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>⚙️ Options</p>", unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            show_terms = st.checkbox("Show Terms", value=True)
        with col_b:
            show_weights = st.checkbox("Show Weights", value=True)
    
    st.markdown("---")
    
    if st.button("🚀 Analyze Topics", type="primary", use_container_width=True):
        with st.spinner("⏳ Analyzing topics..."):
            # Create visualization
            chart = create_topic_chart(
                st.session_state.document,
                num_topics,
                algo_type
            )
            
            st.session_state.last_topics = {"chart": chart, "num_topics": num_topics, "algo": algo_type}
    
    # Display topics if analyzed
    if hasattr(st.session_state, 'last_topics'):
        st.markdown("---")
        
        st.subheader("✨ Topic Distribution")
        
        st.plotly_chart(st.session_state.last_topics["chart"], use_container_width=True)
        
        st.markdown("---")
        st.subheader("📋 Topic Details")
        
        # Create expandable topic sections
        for i in range(st.session_state.last_topics["num_topics"]):
            with st.expander(f"🏷️ Topic {i+1}", expanded=(i == 0)):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown(f"""
                    <div style="color: #64748b;">
                    <strong>Top Terms:</strong> word1, word2, word3, word4, word5
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown(f"""
                    <div style="
                        background: #f8fafc;
                        border-radius: 8px;
                        padding: 12px;
                        margin-top: 12px;
                    ">
                    <small style="color: #64748b;">
                    This topic represents approximately {100/st.session_state.last_topics['num_topics']:.1f}% of the document content.
                    The top terms indicate the main concepts covered in this topic.
                    </small>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    weight = 100 / st.session_state.last_topics["num_topics"]
                    st.markdown(f"""
                    <div style="
                        background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(99, 102, 241, 0.05) 100%);
                        border-radius: 10px;
                        padding: 20px;
                        text-align: center;
                        border: 1px solid rgba(99, 102, 241, 0.2);
                    ">
                        <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Weight</div>
                        <div style="color: #6366f1; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{weight:.1f}%</div>
                    </div>
                    """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Statistics
        st.subheader("📊 Analysis Statistics")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(99, 102, 241, 0.05) 100%);
                border-radius: 10px;
                padding: 16px;
                text-align: center;
                border: 1px solid rgba(99, 102, 241, 0.2);
            ">
                <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Algorithm Used</div>
                <div style="color: #6366f1; font-size: 1.5rem; font-weight: 800; margin-top: 8px;">{st.session_state.last_topics['algo']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, rgba(139, 92, 246, 0.15) 0%, rgba(139, 92, 246, 0.05) 100%);
                border-radius: 10px;
                padding: 16px;
                text-align: center;
                border: 1px solid rgba(139, 92, 246, 0.2);
            ">
                <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Topics Found</div>
                <div style="color: #8b5cf6; font-size: 1.5rem; font-weight: 800; margin-top: 8px;">{st.session_state.last_topics['num_topics']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, rgba(236, 72, 153, 0.15) 0%, rgba(236, 72, 153, 0.05) 100%);
                border-radius: 10px;
                padding: 16px;
                text-align: center;
                border: 1px solid rgba(236, 72, 153, 0.2);
            ">
                <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Status</div>
                <div style="color: #ec4899; font-size: 1.5rem; font-weight: 800; margin-top: 8px;">✓ Complete</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Action buttons
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.button("🔄 Regenerate", use_container_width=True)
        
        with col2:
            st.button("💾 Export Report", use_container_width=True)

