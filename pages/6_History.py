import streamlit as st
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from components.animations import gradient_text, apply_dark_mode_css

st.set_page_config(page_title="History", page_icon="📚", layout="wide")

# Load custom CSS
css_path = Path(__file__).parent.parent / "styles" / "custom.css"
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply dark mode if enabled
apply_dark_mode_css()

gradient_text("📚 Summary History", "#6366f1", "#8b5cf6")

st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.08) 100%);
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(99, 102, 241, 0.2);
    margin-bottom: 30px;
">
    <p style="color: #64748b; margin: 0; line-height: 1.6;">
    Access your previous summarizations, favorites, and saved results. 
    Track your summarization history and manage your saved summaries efficiently.
    </p>
</div>
""", unsafe_allow_html=True)

# Tabs for different views
tab1, tab2, tab3 = st.tabs(["📋 All Summaries", "⭐ Favorites", "📊 Statistics"])

with tab1:
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        search = st.text_input("🔍 Search summaries", placeholder="Search by filename or content...")
    with col2:
        sort_by = st.selectbox("Sort by", ["Recent", "Oldest", "Longest", "Shortest"])
    with col3:
        filter_type = st.selectbox("Filter", ["All", "Abstractive", "Extractive"])
    
    st.markdown("---")
    
    # Sample history data
    history = [
        {
            "title": "Project_Report_2026.pdf",
            "date": "Today, 2:45 PM",
            "type": "Abstractive",
            "words": "1,245 → 280",
            "time": "2.3s",
            "rating": "⭐⭐⭐⭐⭐"
        },
        {
            "title": "Research_Paper.txt",
            "date": "Yesterday, 10:30 AM",
            "type": "Extractive",
            "words": "3,420 → 850",
            "time": "1.8s",
            "rating": "⭐⭐⭐⭐"
        },
        {
            "title": "Article_Summary.docx",
            "date": "Feb 8, 5:15 PM",
            "type": "Hybrid",
            "words": "890 → 220",
            "time": "1.2s",
            "rating": "⭐⭐⭐⭐⭐"
        },
        {
            "title": "News_Report.txt",
            "date": "Feb 7, 3:00 PM",
            "type": "Abstractive",
            "words": "2,100 → 450",
            "time": "2.1s",
            "rating": "⭐⭐⭐"
        },
    ]
    
    for item in history:
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"""
            <div style="
                background: white;
                border-radius: 12px;
                padding: 16px;
                margin-bottom: 12px;
                border: 1px solid #e2e8f0;
                border-left: 4px solid #6366f1;
            ">
                <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                    <div style="flex: 1;">
                        <h4 style="color: #1e293b; margin: 0 0 8px 0;">{item['title']}</h4>
                        <div style="display: flex; gap: 16px; flex-wrap: wrap;">
                            <small style="color: #64748b;">📅 {item['date']}</small>
                            <small style="color: #6366f1; font-weight: 600;">{item['type']}</small>
                            <small style="color: #64748b;">📊 {item['words']}</small>
                            <small style="color: #64748b;">⚡ {item['time']}</small>
                        </div>
                        <div style="margin-top: 8px;">
                            <span style="color: #ec4899;">{item['rating']}</span>
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.button("👁️", key=f"view_{item['title']}", use_container_width=True)
            with col_b:
                st.button("❤️", key=f"fav_{item['title']}", use_container_width=True)
            with col_c:
                st.button("⋯", key=f"menu_{item['title']}", use_container_width=True)

with tab2:
    st.subheader("Your Favorite Summaries")
    
    favorites = [item for item in history[:2]]
    
    if favorites:
        for item in favorites:
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, rgba(236, 72, 153, 0.1) 0%, rgba(236, 72, 153, 0.05) 100%);
                    border-radius: 12px;
                    padding: 16px;
                    margin-bottom: 12px;
                    border: 1px solid rgba(236, 72, 153, 0.2);
                    border-left: 4px solid #ec4899;
                ">
                    <h4 style="color: #be185d; margin: 0 0 8px 0;">⭐ {item['title']}</h4>
                    <p style="color: #64748b; margin: 0;">{item['rating']} • {item['date']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.button("📥", key=f"dl_{item['title']}", use_container_width=True)
    else:
        st.info("No favorites yet. Star your favorite summaries to save them here!")

with tab3:
    st.subheader("Your Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(99, 102, 241, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(99, 102, 241, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Total Summaries</div>
            <div style="color: #6366f1; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">24</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, rgba(139, 92, 246, 0.15) 0%, rgba(139, 92, 246, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(139, 92, 246, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Avg Compression</div>
            <div style="color: #8b5cf6; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">79%</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, rgba(236, 72, 153, 0.15) 0%, rgba(236, 72, 153, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(236, 72, 153, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Avg Processing Time</div>
            <div style="color: #ec4899; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">1.85s</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(16, 185, 129, 0.05) 100%);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(16, 185, 129, 0.2);
        ">
            <div style="color: #64748b; font-size: 0.85rem; font-weight: 600;">Total Words Processed</div>
            <div style="color: #10b981; font-size: 1.75rem; font-weight: 800; margin-top: 8px;">245K</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("<p style='color: #64748b; font-weight: 600; margin: 20px 0 10px 0;'>Monthly Activity</p>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style="
        background: white;
        border-radius: 12px;
        padding: 20px;
        border: 1px solid #e2e8f0;
    ">
        <div style="display: flex; align-items: flex-end; gap: 4px; height: 150px;">
    """, unsafe_allow_html=True)
    
    months = [
        ("Jan", 12), ("Feb", 24), ("Mar", 18), ("Apr", 15), ("May", 20), ("Jun", 16),
        ("Jul", 22), ("Aug", 19), ("Sep", 14), ("Oct", 25), ("Nov", 21), ("Dec", 28)
    ]
    
    for month, count in months:
        height = (count / 30) * 100
        st.markdown(f"""
        <div style="flex: 1; display: flex; flex-direction: column; align-items: center;">
            <div style="
                background: linear-gradient(180deg, #6366f1 0%, #8b5cf6 100%);
                width: 100%;
                height: {height}%;
                border-radius: 4px 4px 0 0;
                opacity: 0.8;
            "></div>
            <small style="color: #64748b; margin-top: 4px;">{month}</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
