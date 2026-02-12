"""Animation and transition effects"""
import streamlit as st
import time


def apply_dark_mode_css():
    """
    Apply dark mode CSS if dark mode is enabled in session state
    """
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = False
    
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
            
            [data-testid="metric-container"] {
                background-color: #1e293b !important;
                color: #f1f5f9 !important;
            }
            
            input[type="text"],
            input[type="password"],
            input[type="email"],
            textarea {
                background-color: #0f172a !important;
                color: #f1f5f9 !important;
                border-color: #334155 !important;
            }
            
            [data-testid="stDataFrame"] {
                background-color: #1e293b !important;
                color: #f1f5f9 !important;
            }
        </style>
        """, unsafe_allow_html=True)


def loading_animation(message="Processing...", duration=2):
    """
    Display a professional loading animation
    
    Args:
        message (str): Loading message to display
        duration (float): Duration in seconds
    """
    col1, col2 = st.columns([1, 4])
    
    with col1:
        st.markdown("""
        <div style="
            width: 30px;
            height: 30px;
            border: 3px solid rgba(99, 102, 241, 0.2);
            border-top: 3px solid #6366f1;
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
        "></div>
        <style>
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
        </style>
        """, unsafe_allow_html=True)
    
    with col2:
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for percent_complete in range(100):
            progress_bar.progress(percent_complete + 1)
            status_text.text(f"{message} {percent_complete + 1}%")
            time.sleep(duration / 100)
        
        progress_bar.empty()
        status_text.empty()


def animated_card(title, content, icon="📊", color="#6366f1"):
    """
    Display an animated card with smooth transitions
    
    Args:
        title (str): Card title
        content (str): Card content
        icon (str): Icon emoji
        color (str): Primary color
    """
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border-radius: 12px;
        padding: 24px;
        border: 1px solid #e2e8f0;
        margin: 16px 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        animation: slideIn 0.6s ease-out;
        border-left: 4px solid {color};
    "
    onmouseover="
        this.style.transform = 'translateY(-8px)';
        this.style.boxShadow = '0 20px 25px -5px rgba(0, 0, 0, 0.15)';
        this.style.borderLeftColor = '{color}';
    "
    onmouseout="
        this.style.transform = 'translateY(0)';
        this.style.boxShadow = '0 4px 6px -1px rgba(0, 0, 0, 0.1)';
    ">
        <h3 style="
            color: {color};
            font-weight: 700;
            margin: 0 0 12px 0;
            font-size: 1.25rem;
        ">{icon} {title}</h3>
        <p style="
            color: #64748b;
            margin: 0;
            line-height: 1.6;
            font-size: 0.95rem;
        ">{content}</p>
    </div>
    <style>
        @keyframes slideIn {{
            from {{
                opacity: 0;
                transform: translateX(-30px);
            }}
            to {{
                opacity: 1;
                transform: translateX(0);
            }}
        }}
    </style>
    """, unsafe_allow_html=True)


def stat_card(label, value, change=None, color="#6366f1"):
    """
    Display an animated statistics card
    
    Args:
        label (str): Stat label
        value (str): Stat value
        change (str): Change indicator
        color (str): Primary color
    """
    
    change_html = f'<p style="color: #10b981; font-size: 0.85rem; margin: 8px 0 0 0;">{change}</p>' if change else ''
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, {color}15 0%, {color}08 100%);
        border-radius: 12px;
        padding: 20px;
        border: 1px solid {color}30;
        text-align: center;
        transition: all 0.4s ease;
        animation: scaleIn 0.5s ease-out;
    "
    onmouseover="
        this.style.transform = 'scale(1.05)';
        this.style.boxShadow = '0 10px 15px -3px {color}30';
    "
    onmouseout="
        this.style.transform = 'scale(1)';
        this.style.boxShadow = 'none';
    ">
        <p style="
            color: #64748b;
            margin: 0;
            font-size: 0.85rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        ">{label}</p>
        <h2 style="
            color: {color};
            margin: 8px 0;
            font-size: 2rem;
            font-weight: 800;
        ">{value}</h2>
        {change_html}
    </div>
    <style>
        @keyframes scaleIn {{
            from {{
                opacity: 0;
                transform: scale(0.95);
            }}
            to {{
                opacity: 1;
                transform: scale(1);
            }}
        }}
    </style>
    """, unsafe_allow_html=True)


def gradient_text(text, gradient_from="#6366f1", gradient_to="#8b5cf6"):
    """
    Display text with gradient effect
    
    Args:
        text (str): Text to display
        gradient_from (str): Gradient start color
        gradient_to (str): Gradient end color
    """
    
    st.markdown(f"""
    <h1 style="
        background: linear-gradient(135deg, {gradient_from} 0%, {gradient_to} 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 800;
        font-size: 2.5rem;
        margin-bottom: 1.5rem;
        animation: fadeIn 0.8s ease-out;
        letter-spacing: -0.5px;
    ">{text}</h1>
    <style>
        @keyframes fadeIn {{
            from {{
                opacity: 0;
                transform: translateY(20px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
    </style>
    """, unsafe_allow_html=True)


def pulse_button(label, key=None):
    """
    Display a pulsing button
    
    Args:
        label (str): Button label
        key (str): Button key
    """
    
    st.markdown(f"""
    <style>
        @keyframes pulse {{
            0% {{
                box-shadow: 0 0 0 0 rgba(99, 102, 241, 0.7);
            }}
            70% {{
                box-shadow: 0 0 0 10px rgba(99, 102, 241, 0);
            }}
            100% {{
                box-shadow: 0 0 0 0 rgba(99, 102, 241, 0);
            }}
        }}
        
        .pulse-btn {{
            animation: pulse 2s infinite;
        }}
    </style>
    """, unsafe_allow_html=True)
    
    return st.button(label, key=key, use_container_width=True)


def feature_showcase(features):
    """
    Display features in an animated grid
    
    Args:
        features (list): List of feature dicts with 'icon', 'title', 'description'
    """
    
    cols = st.columns(len(features))
    
    for idx, (col, feature) in enumerate(zip(cols, features)):
        with col:
            st.markdown(f"""
            <div style="
                background: white;
                border-radius: 12px;
                padding: 24px;
                text-align: center;
                border: 1px solid #e2e8f0;
                transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                animation: fadeIn 0.6s ease-out {0.1 * idx}s backwards;
            "
            onmouseover="
                this.style.transform = 'translateY(-8px)';
                this.style.boxShadow = '0 20px 25px -5px rgba(99, 102, 241, 0.15)';
                this.style.borderColor = '#6366f1';
            "
            onmouseout="
                this.style.transform = 'translateY(0)';
                this.style.boxShadow = '0 4px 6px -1px rgba(0, 0, 0, 0.1)';
                this.style.borderColor = '#e2e8f0';
            ">
                <div style="font-size: 3rem; margin-bottom: 12px;">{feature['icon']}</div>
                <h3 style="
                    color: #1e293b;
                    font-weight: 700;
                    margin: 12px 0;
                    font-size: 1.125rem;
                ">{feature['title']}</h3>
                <p style="
                    color: #64748b;
                    margin: 0;
                    font-size: 0.875rem;
                    line-height: 1.5;
                ">{feature['description']}</p>
            </div>
            <style>
                @keyframes fadeIn {{
                    from {{
                        opacity: 0;
                        transform: translateY(20px);
                    }}
                    to {{
                        opacity: 1;
                        transform: translateY(0);
                    }}
                }}
            </style>
            """, unsafe_allow_html=True)

