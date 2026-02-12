import streamlit as st
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from components.uploader import upload_document
from components.animations import gradient_text, animated_card, feature_showcase, apply_dark_mode_css

st.set_page_config(page_title="Upload Document", page_icon="📤", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
apply_dark_mode_css()

gradient_text("📤 Upload Your Text", "#6366f1", "#8b5cf6")

st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(99, 102, 241, 0.2);
    margin-bottom: 30px;
">
    <p style="color: #64748b; margin: 0; line-height: 1.6;">
    Upload a document or paste text directly to get started with summarization. 
    Supported formats include TXT, PDF, and DOCX files. Then proceed to the Summarize page to generate intelligent summaries.
    </p>
</div>
""", unsafe_allow_html=True)

# Create tabs for different upload methods
tab1, tab2 = st.tabs(["📁 Upload File", "📝 Paste Text"])

with tab1:
    st.subheader("Upload a File")
    
    # Info box
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.1) 0%, rgba(236, 72, 153, 0.05) 100%);
        border-radius: 10px;
        padding: 16px;
        border-left: 4px solid #8b5cf6;
        margin-bottom: 20px;
    ">
        <p style="color: #6b21a8; margin: 0; font-weight: 500;">
        ✨ Supported formats: TXT, PDF, DOCX (Max 100MB)
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["txt", "pdf", "docx", "doc"],
        help="Supported formats: TXT, PDF, DOCX",
        label_visibility="collapsed"
    )
    
    if uploaded_file:
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"<p style='color: #64748b;'>📋 <strong>{uploaded_file.name}</strong></p>", unsafe_allow_html=True)
        
        with col2:
            if st.button("Load File", type="primary", use_container_width=True):
                with st.spinner("🔄 Processing file..."):
                    if upload_document(uploaded_file):
                        st.success(f"✅ Document '{uploaded_file.name}' loaded successfully!", icon="✨")
                        st.balloons()

with tab2:
    st.subheader("Paste Text Directly")
    
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(10, 191, 130, 0.05) 100%);
        border-radius: 10px;
        padding: 16px;
        border-left: 4px solid #10b981;
        margin-bottom: 20px;
    ">
        <p style="color: #065f46; margin: 0; font-weight: 500;">
        💡 Tip: You can paste any text content here for instant analysis.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    text_input = st.text_area(
        "Paste your text here:",
        height=300,
        placeholder="Enter text to analyze...",
        label_visibility="collapsed"
    )
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if text_input:
            char_count = len(text_input)
            word_count = len(text_input.split())
            st.markdown(f"<small style='color: #64748b;'>📊 {char_count} characters • {word_count} words</small>", unsafe_allow_html=True)
    
    with col2:
        if st.button("Load Text", type="primary", use_container_width=True):
            if text_input.strip():
                # Save to session state
                st.session_state.document = text_input
                st.session_state.document_name = "pasted_text"
                st.success("✅ Text loaded successfully!", icon="✨")
                st.balloons()
            else:
                st.error("⚠️ Please enter some text")

# Display current document info
if st.session_state.get("document"):
    st.markdown("---")
    
    st.subheader("📋 Current Document")
    
    doc = st.session_state.document
    word_count = len(doc.split())
    char_count = len(doc)
    paragraph_count = len([p for p in doc.split("\n\n") if p.strip()])
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(99, 102, 241, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(99, 102, 241, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">Characters</div>
            <div style="color: #6366f1; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{char_count:,}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.15) 0%, rgba(139, 92, 246, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(139, 92, 246, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">Words</div>
            <div style="color: #8b5cf6; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{word_count:,}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, rgba(236, 72, 153, 0.15) 0%, rgba(236, 72, 153, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(236, 72, 153, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">Paragraphs</div>
            <div style="color: #ec4899; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">{paragraph_count}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(16, 185, 129, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(16, 185, 129, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">Status</div>
            <div style="color: #10b981; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">✓ Ready</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    with st.expander("👀 Preview Document", expanded=False):
        preview_text = doc[:500] + "..." if len(doc) > 500 else doc
        st.markdown(f"""
        <div style="
            background: #f8fafc;
            border-radius: 10px;
            padding: 20px;
            border: 1px solid #e2e8f0;
            font-family: 'Fira Code', monospace;
            line-height: 1.6;
            color: #1e293b;
        ">{preview_text}</div>
        """, unsafe_allow_html=True)

