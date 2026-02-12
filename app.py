import streamlit as st
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from components.animations import gradient_text, animated_card, feature_showcase, stat_card, apply_dark_mode_css

# Set page config
st.set_page_config(
    page_title="Text Summarization Platform",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "NLP-Powered Text Summarization Platform v2.0",
        'Get Help': None,
        'Report a Bug': None
    }
)

# Load custom CSS
css_path = Path(__file__).parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Session state initialization
if "document" not in st.session_state:
    st.session_state.document = None
if "document_name" not in st.session_state:
    st.session_state.document_name = None
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Sidebar with enhanced styling
st.sidebar.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 20px;
">
    <h2 style="
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        font-size: 1.5rem;
    ">� Text Summarizer</h2>
    <p style="color: #64748b; margin: 8px 0 0 0;">AI-Powered Text Condensing</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

# Dark mode toggle in sidebar
col1, col2 = st.sidebar.columns([1, 1])
with col1:
    st.sidebar.markdown("**Theme:**")
with col2:
    dark_mode_toggle = st.sidebar.checkbox(
        "🌙 Dark Mode",
        value=st.session_state.dark_mode,
        key="dark_mode_toggle"
    )
    st.session_state.dark_mode = dark_mode_toggle

# Apply dark mode CSS helpers and set a root attribute/class so CSS selectors work
try:
    # Inject component-level CSS adjustments
    apply_dark_mode_css()
except Exception:
    pass

if st.session_state.dark_mode:
    st.markdown(
        """
        <script>
        (function(){
            try {
                document.documentElement.setAttribute('data-theme', 'dark');
                document.body.classList.add('dark-mode');
            } catch(e) { console.warn(e); }
        })();
        </script>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """
        <script>
        (function(){
            try {
                document.documentElement.removeAttribute('data-theme');
                document.body.classList.remove('dark-mode');
            } catch(e) { console.warn(e); }
        })();
        </script>
        """,
        unsafe_allow_html=True,
    )

# Apply theme-specific CSS
if st.session_state.dark_mode:
    st.markdown("""
    <style>
        [data-testid="stMain"] {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #f1f5f9;
        }
        
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(15, 23, 42, 0.8) 0%, rgba(30, 41, 59, 0.8) 100%);
            border-right: 1px solid #334155;
        }
        
        .stTabs [data-baseweb="tab"] {
            background-color: #1e293b !important;
            color: #cbd5e1 !important;
        }
        
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #818cf8 0%, #a78bfa 100%) !important;
        }
    </style>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(236, 72, 153, 0.08) 100%);
    border-radius: 12px;
    padding: 24px;
    border: 1px solid rgba(99, 102, 241, 0.2);
    margin-bottom: 32px;
    animation: slideInLeft 0.7s ease-out;
">
    <h3 style="color: #1e293b; margin: 0 0 12px 0;">✨ Welcome to Intelligent Text Summarization</h3>
    <p style="color: #64748b; margin: 0; line-height: 1.8;">
    Transform your long documents into concise, meaningful summaries using cutting-edge AI technology. Choose from multiple summarization methods to get the insights you need, faster.
    </p>
</div>
""", unsafe_allow_html=True)

# Feature showcase
features = [
    {
        'icon': '📤',
        'title': 'Easy Upload',
        'description': 'Upload any text document instantly'
    },
    {
        'icon': '🤖',
        'title': 'AI Summarization',
        'description': 'Multiple AI-powered summarization methods'
    },
    {
        'icon': '📦',
        'title': 'Batch Processing',
        'description': 'Summarize multiple documents at once'
    },
    {
        'icon': '⚔️',
        'title': 'Compare Methods',
        'description': 'Side-by-side algorithm comparison'
    },
    {
        'icon': '📊',
        'title': 'Deep Analytics',
        'description': 'Readability, complexity & insights'
    },
    {
        'icon': '📚',
        'title': 'History & Save',
        'description': 'Track all summaries and access anytime'
    }
]

feature_showcase(features)

st.markdown("---")

# Current document status
st.subheader("📋 Ready to Summarize?")

col1, col2, col3 = st.columns(3)

with col1:
    stat_card(
        "Document Status",
        "Ready" if st.session_state.document else "Pending",
        color="#6366f1" if st.session_state.document else "#64748b"
    )

with col2:
    if st.session_state.document:
        word_count = len(st.session_state.document.split())
        stat_card("Words", f"{word_count:,}", color="#8b5cf6")
    else:
        stat_card("Words", "0", color="#64748b")

with col3:
    if st.session_state.document:
        char_count = len(st.session_state.document)
        stat_card("Characters", f"{char_count:,}", color="#ec4899")
    else:
        stat_card("Characters", "0", color="#64748b")

if st.session_state.document:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
        border-radius: 12px;
        border-left: 4px solid #10b981;
        padding: 16px 20px;
        margin-top: 20px;
    ">
        <h4 style="color: #065f46; margin: 0;">✅ Text Loaded!</h4>
        <p style="color: #047857; margin: 8px 0 0 0;">
        <strong>{}</strong> is ready for summarization. Go to the <strong>Summarize</strong> page to generate summaries!
        </p>
    </div>
    """.format(st.session_state.document_name), unsafe_allow_html=True)
else:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(99, 102, 241, 0.05) 100%);
        border-radius: 12px;
        border-left: 4px solid #6366f1;
        padding: 16px 20px;
        margin-top: 20px;
    ">
        <h4 style="color: #312e81; margin: 0;">👈 Get Started</h4>
        <p style="color: #4f46e5; margin: 8px 0 0 0;">
        Use the <strong>Upload</strong> page to paste or upload text. Then go to <strong>Summarize</strong> to generate summaries!
        </p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
---
<div style="text-align: center; color: #64748b; padding: 20px 0; font-size: 0.85rem;">
    <p>🚀 Powered by Advanced NLP & Machine Learning</p>
    <p>© 2026 Document Analysis Platform. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)

