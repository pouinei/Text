import streamlit as st
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from components.animations import gradient_text, apply_dark_mode_css

st.set_page_config(page_title="Batch Summarize", page_icon="📦", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
apply_dark_mode_css()

gradient_text("📦 Batch Summarization", "#6366f1", "#8b5cf6")

st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(99, 102, 241, 0.2);
    margin-bottom: 30px;
">
    <p style="color: #64748b; margin: 0; line-height: 1.6;">
    Process multiple documents simultaneously and generate summaries in bulk. 
    Perfect for analyzing large document collections efficiently.
    </p>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📤 Upload Multiple Files", "⚙️ Configuration", "📊 Results"])

with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Upload Multiple Documents")
        uploaded_files = st.file_uploader(
            "Choose files to summarize",
            type=["txt", "pdf", "docx"],
            accept_multiple_files=True,
            label_visibility="collapsed"
        )
        
        if uploaded_files:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
                border-radius: 10px;
                padding: 12px;
                border-left: 4px solid #10b981;
                margin-top: 16px;
            ">
                <p style="color: #065f46; margin: 0;"><strong>{len(uploaded_files)} file(s)</strong> ready to process</p>
            </div>
            """, unsafe_allow_html=True)
            
            for idx, file in enumerate(uploaded_files, 1):
                st.markdown(f"<small style='color: #64748b;'>{idx}. {file.name} ({file.size} bytes)</small>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>📋 File Stats</p>", unsafe_allow_html=True)
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(99, 102, 241, 0.05) 100%);
            border-radius: 10px;
            padding: 16px;
            text-align: center;
            border: 1px solid rgba(99, 102, 241, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Total Files</div>
            <div style="color: #6366f1; font-size: 2rem; font-weight: 800; margin-top: 8px;">{len(uploaded_files) if uploaded_files else 0}</div>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🎯 Summarization Type</p>", unsafe_allow_html=True)
        summary_type = st.radio("", ["Abstractive", "Extractive"], label_visibility="collapsed")
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>📊 Summary Length</p>", unsafe_allow_html=True)
        summary_length = st.slider("", 1, 5, 3, label_visibility="collapsed")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>🌍 Language</p>", unsafe_allow_html=True)
        language = st.selectbox("", ["English", "Spanish", "French", "German", "Chinese"], label_visibility="collapsed")
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>💾 Export Format</p>", unsafe_allow_html=True)
        export_format = st.selectbox("", ["TXT", "PDF", "DOCX", "JSON", "CSV"], label_visibility="collapsed")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        include_stats = st.checkbox("Include Statistics", value=True)
    with col2:
        include_metadata = st.checkbox("Include Metadata", value=True)
    
    if st.button("🚀 Start Batch Processing", type="primary", use_container_width=True):
        st.session_state.batch_processing = True

with tab3:
    if st.session_state.get("batch_processing"):
        st.subheader("📈 Processing Results")
        
        # Sample results
        results = [
            {"file": "document1.txt", "status": "✅ Completed", "words_before": 1500, "words_after": 300, "ratio": "80%"},
            {"file": "document2.pdf", "status": "✅ Completed", "words_before": 2300, "words_after": 450, "ratio": "80%"},
            {"file": "document3.docx", "status": "✅ Completed", "words_before": 1800, "words_after": 360, "ratio": "80%"},
        ]
        
        for result in results:
            st.markdown(f"""
            <div style="
                background: white;
                border-radius: 10px;
                padding: 16px;
                margin-bottom: 12px;
                border: 1px solid #e2e8f0;
                border-left: 4px solid #10b981;
            ">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <p style="color: #1e293b; margin: 0; font-weight: 600;">{result['file']}</p>
                        <small style="color: #64748b;">Words: {result['words_before']} → {result['words_after']} ({result['ratio']} reduction)</small>
                    </div>
                    <span style="color: #10b981; font-weight: 600;">{result['status']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.button("📥 Download All", use_container_width=True)
        with col2:
            st.button("💾 Save Results", use_container_width=True)
        with col3:
            st.button("📧 Email Report", use_container_width=True)
    else:
        st.info("📤 Upload documents and configure settings to see batch processing results")
