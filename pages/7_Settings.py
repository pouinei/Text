import streamlit as st
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from components.animations import gradient_text, apply_dark_mode_css

st.set_page_config(page_title="Settings", page_icon="⚙️", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
apply_dark_mode_css()

gradient_text("⚙️ Settings & Preferences", "#6366f1", "#8b5cf6")

st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(99, 102, 241, 0.2);
    margin-bottom: 30px;
">
    <p style="color: #64748b; margin: 0; line-height: 1.6;">
    Customize your summarization preferences, API settings, and notification options 
    to optimize your experience.
    </p>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(["🎯 Summarization", "🌍 Language", "📧 Notifications", "💻 Advanced", "🎨 Appearance"])

with tab1:
    st.subheader("Default Summarization Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>Default Method</p>", unsafe_allow_html=True)
        default_method = st.radio("Default Method", ["Abstractive", "Extractive", "Hybrid"], label_visibility="collapsed")
    
    with col2:
        st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>Default Length</p>", unsafe_allow_html=True)
        default_length = st.slider("Default Length", 1, 5, 3, label_visibility="collapsed")
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Algorithm Preferences</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        use_transformer = st.checkbox("Use Transformer Models", value=True)
        use_bert = st.checkbox("Use BERT-based Summarization", value=True)
    
    with col2:
        use_gpt = st.checkbox("Use GPT-based Summarization", value=False)
        use_custom = st.checkbox("Allow Custom Models", value=False)
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Quality Settings</p>", unsafe_allow_html=True)
    
    quality_level = st.select_slider("Quality Level", options=["Basic", "Standard", "Advanced", "Expert"], value="Standard")
    
    max_tokens = st.slider("Maximum Tokens", 50, 1000, 300, step=50)

with tab2:
    st.subheader("Language Settings")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>Primary Language</p>", unsafe_allow_html=True)
    primary_lang = st.selectbox("Primary Language", ["English", "Spanish", "French", "German", "Chinese", "Japanese"], label_visibility="collapsed")
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Supported Languages</p>", unsafe_allow_html=True)
    
    languages = {
        "English": True,
        "Spanish": True,
        "French": False,
        "German": False,
        "Italian": False,
        "Portuguese": False,
        "Chinese": False,
        "Japanese": False,
        "Korean": False,
        "Russian": False
    }
    
    col1, col2 = st.columns(2)
    for idx, (lang, enabled) in enumerate(languages.items()):
        with col1 if idx < 5 else col2:
            st.checkbox(lang, value=enabled)

with tab3:
    st.subheader("Notifications & Alerts")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>Email Notifications</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        notify_complete = st.checkbox("Notify when summarization completes", value=True)
        notify_batch = st.checkbox("Notify for batch processing completion", value=True)
    
    with col2:
        notify_error = st.checkbox("Notify on errors", value=True)
        notify_tips = st.checkbox("Weekly tips and suggestions", value=False)
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>In-App Notifications</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        notify_updates = st.checkbox("Show feature updates", value=True)
    
    with col2:
        notify_performance = st.checkbox("Show performance metrics", value=True)

with tab4:
    st.subheader("Advanced Settings")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin-bottom: 10px;'>API Settings</p>", unsafe_allow_html=True)
    
    api_key = st.text_input("API Key", type="password", placeholder="Enter your API key...")
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Cache Settings</p>", unsafe_allow_html=True)
    
    enable_cache = st.checkbox("Enable result caching", value=True)
    cache_expiry = st.slider("Cache expiration (days)", 1, 30, 7)
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Developer Options</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        debug_mode = st.checkbox("Enable debug mode", value=False)
    
    with col2:
        verbose_logging = st.checkbox("Verbose logging", value=False)
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Data & Privacy</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        analytics = st.checkbox("Share usage analytics", value=True)
    
    with col2:
        privacy_mode = st.checkbox("Privacy mode (no history)", value=False)

with tab5:
    st.subheader("Appearance Settings")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Theme</p>", unsafe_allow_html=True)
    
    theme = st.radio(
        "Select your preferred theme:",
        ["☀️ Light Mode", "🌙 Dark Mode", "🔄 Auto (System)"],
        label_visibility="collapsed"
    )
    
    if theme == "☀️ Light Mode":
        st.session_state.dark_mode = False
    elif theme == "🌙 Dark Mode":
        st.session_state.dark_mode = True
    
    st.info(f"Current theme: {theme}")
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Display Options</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        animations = st.checkbox("Enable animations", value=True, help="Smooth transitions and effects")
    
    with col2:
        compact_view = st.checkbox("Compact view", value=False, help="Reduce spacing between elements")
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Font Size</p>", unsafe_allow_html=True)
    
    font_size = st.select_slider(
        "Text size:",
        options=["Small", "Normal", "Large"],
        value="Normal",
        label_visibility="collapsed"
    )
    
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.1) 100%);
        border-radius: 8px;
        padding: 12px 16px;
        margin-top: 20px;
    ">
        <p style="margin: 0; font-size: 0.9rem; color: #64748b;">
        ℹ️ Theme changes are applied across all pages immediately.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("💾 Save Settings", type="primary", use_container_width=True):
        st.success("✅ Settings saved successfully!")

with col2:
    if st.button("🔄 Reset to Default", use_container_width=True):
        st.warning("Settings reset to default")

with col3:
    if st.button("📥 Export Settings", use_container_width=True):
        st.info("Settings exported as JSON")
