import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from components.summary_viewer import generate_summary
from components.animations import gradient_text, animated_card, loading_animation, apply_dark_mode_css

st.set_page_config(page_title="Summary", page_icon="📝", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
apply_dark_mode_css()

gradient_text("📝 Summarize Text", "#6366f1", "#8b5cf6")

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
        Generate intelligent summaries of your text using advanced AI algorithms. Choose between abstractive 
        (AI-generated) or extractive (key sentences) summarization to condense your text effectively.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1.5])
    
    with col1:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>📋 Summary Type</p>", unsafe_allow_html=True)
        summary_type = st.radio(
            "Summary Type:",
            ["Extractive", "Abstractive"],
            help="Extractive: Key sentences (NLP) | Abstractive: AI-generated (not available)",
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>⏱️ Summary Length</p>", unsafe_allow_html=True)
        summary_length = st.slider(
            "Summary Length",
            min_value=1,
            max_value=5,
            value=3,
            help="1=Very Brief, 5=Comprehensive",
            label_visibility="collapsed"
        )
    
    with col3:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🎯 Quick Settings</p>", unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            include_keywords = st.checkbox("Include Keywords", value=True)
        with col_b:
            highlight_sentences = st.checkbox("Highlight Key Sentences", value=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns([1, 4])
    
    with col1:
        if st.button("🚀 Generate Summary", type="primary", use_container_width=True):
            with st.spinner("⏳ Generating summary..."):
                summary = generate_summary(
                    st.session_state.document,
                    summary_type,
                    summary_length
                )
                
                # Save to session state for later use
                st.session_state.last_summary = summary
    
    with col2:
        pass
    
    # Display summary if generated
    if hasattr(st.session_state, 'last_summary'):
        st.markdown("---")
        
        st.subheader("✨ Generated Summary")
        
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%);
            border-radius: 12px;
            padding: 24px;
            border: 1px solid rgba(99, 102, 241, 0.2);
            line-height: 1.8;
            color: var(--text-color);
            font-size: 1rem;
        ">
            {st.session_state.last_summary}
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("")
        
        # Action buttons
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            st.download_button(
                label="📥 Download Summary",
                data=st.session_state.last_summary,
                file_name="document_summary.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        with col2:
            if st.button("📋 Copy to Clipboard", use_container_width=True):
                st.success("✅ Copied to clipboard!")
        
        with col3:
            if st.button("🔄 Regenerate", use_container_width=True):
                st.rerun()
        
        # Statistics
        st.markdown("---")
        st.subheader("📊 Summary Statistics")
        
        original_words = len(st.session_state.document.split())
        summary_words = len(st.session_state.last_summary.split())
        compression_ratio = (1 - summary_words / original_words) * 100 if original_words > 0 else 0
        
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
                <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Original Words</div>
                <div style="color: #6366f1; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{original_words:,}</div>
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
                <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Summary Words</div>
                <div style="color: #8b5cf6; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{summary_words:,}</div>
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
                <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Compression Ratio</div>
                <div style="color: #ec4899; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{compression_ratio:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)

