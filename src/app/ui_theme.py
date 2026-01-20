"""
ChatGPT/Claude-Style Minimalist Theme for Streamlit
====================================================
A clean, professional grayscale theme inspired by modern AI chat apps.

Color Palette:
- Light Background: #FFFFFF
- Dark Background: #111111 / #1A1A1A
- Light Text: #202020
- Dark Text: #EAEAEA
- Neutral Border Light: #E5E5E5
- Neutral Border Dark: #2A2A2A
- Interactive Accent: #4A90E2
- Subtle Hover: #F5F5F5 (light) / #1F1F1F (dark)
- Muted Text: #8B8B8B

Typography:
- Font Family: Inter, system-ui, -apple-system, sans-serif
- Headings: 600 weight (SemiBold)
- Body: 400 weight (Regular)
- Chat Messages: 15-16px
"""

import streamlit as st


def get_theme_css(is_dark_mode: bool = False) -> str:
    """
    Generate comprehensive CSS for ChatGPT/Claude-style minimalist theme.
    
    Args:
        is_dark_mode: Whether to use dark mode colors
        
    Returns:
        Complete CSS string for the theme
    """
    
    if is_dark_mode:
        # Dark Mode Colors
        bg_primary = "#111111"
        bg_secondary = "#1A1A1A"
        bg_tertiary = "#1F1F1F"
        bg_hover = "#252525"
        text_primary = "#EAEAEA"
        text_secondary = "#A0A0A0"
        text_muted = "#6B6B6B"
        border_color = "#2A2A2A"
        border_subtle = "#333333"
        accent = "#4A90E2"
        accent_hover = "#5BA0F2"
        user_bubble_bg = "#2A2A2A"
        ai_bubble_bg = "#1A1A1A"
        card_bg = "#1A1A1A"
        input_bg = "#1A1A1A"
        success_bg = "#1A2E1A"
        success_border = "#2E7D32"
        success_text = "#81C784"
        warning_bg = "#2E2A1A"
        warning_border = "#F57C00"
        warning_text = "#FFB74D"
        info_bg = "#1A2A3E"
        info_border = "#1976D2"
        info_text = "#64B5F6"
        shadow = "0 2px 8px rgba(0, 0, 0, 0.3)"
        shadow_hover = "0 4px 16px rgba(0, 0, 0, 0.4)"
    else:
        # Light Mode Colors
        bg_primary = "#FFFFFF"
        bg_secondary = "#F9F9F9"
        bg_tertiary = "#F5F5F5"
        bg_hover = "#EFEFEF"
        text_primary = "#202020"
        text_secondary = "#5A5A5A"
        text_muted = "#8B8B8B"
        border_color = "#E5E5E5"
        border_subtle = "#EEEEEE"
        accent = "#4A90E2"
        accent_hover = "#3A80D2"
        user_bubble_bg = "#F0F0F0"
        ai_bubble_bg = "#FFFFFF"
        card_bg = "#FFFFFF"
        input_bg = "#FFFFFF"
        success_bg = "#F0FDF4"
        success_border = "#86EFAC"
        success_text = "#166534"
        warning_bg = "#FFFBEB"
        warning_border = "#FCD34D"
        warning_text = "#92400E"
        info_bg = "#EFF6FF"
        info_border = "#93C5FD"
        info_text = "#1E40AF"
        shadow = "0 1px 3px rgba(0, 0, 0, 0.08)"
        shadow_hover = "0 4px 12px rgba(0, 0, 0, 0.12)"
    
    css = f"""
    <style>
    /* ========================================
       GOOGLE FONTS - INTER
    ======================================== */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* ========================================
       GLOBAL RESET & BASE STYLES
    ======================================== */
    .stApp {{
        background-color: {bg_primary} !important;
        font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    }}
    
    * {{
        font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    }}
    
    /* Base text styling */
    .stApp, .stApp * {{
        color: {text_primary};
    }}
    
    /* ========================================
       HEADER - MINIMAL BRANDING
    ======================================== */
    .app-header {{
        text-align: center;
        padding: 2rem 0 1.5rem 0;
        border-bottom: 1px solid {border_color};
        margin-bottom: 2rem;
    }}
    
    .app-header h1 {{
        font-size: 1.75rem;
        font-weight: 600;
        color: {text_primary};
        margin: 0;
        letter-spacing: -0.02em;
    }}
    
    .app-header p {{
        font-size: 0.9rem;
        color: {text_secondary};
        margin-top: 0.5rem;
    }}
    
    /* ========================================
       TYPOGRAPHY
    ======================================== */
    h1, h2, h3, h4, h5, h6 {{
        font-family: 'Inter', system-ui, sans-serif !important;
        font-weight: 600 !important;
        color: {text_primary} !important;
        letter-spacing: -0.01em;
    }}
    
    h1 {{ font-size: 1.75rem !important; }}
    h2 {{ font-size: 1.4rem !important; }}
    h3 {{ font-size: 1.15rem !important; }}
    h4 {{ font-size: 1rem !important; }}
    
    p, span, label, div {{
        font-family: 'Inter', system-ui, sans-serif !important;
    }}
    
    /* ========================================
       SIDEBAR - CLEAN & MINIMAL
    ======================================== */
    [data-testid="stSidebar"] {{
        background-color: {bg_secondary} !important;
        border-right: 1px solid {border_color} !important;
    }}
    
    [data-testid="stSidebar"] > div:first-child {{
        background-color: {bg_secondary} !important;
    }}
    
    [data-testid="stSidebar"] * {{
        color: {text_primary} !important;
    }}
    
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {{
        color: {text_primary} !important;
        font-weight: 600 !important;
    }}
    
    /* ========================================
       CARDS - SUBTLE & CLEAN
    ======================================== */
    .minimal-card {{
        background: {card_bg};
        border: 1px solid {border_color};
        border-radius: 12px;
        padding: 1.25rem;
        margin: 0.75rem 0;
        box-shadow: {shadow};
        transition: all 0.2s ease;
    }}
    
    .minimal-card:hover {{
        box-shadow: {shadow_hover};
    }}
    
    .minimal-card h3 {{
        font-size: 1rem;
        font-weight: 600;
        color: {text_primary};
        margin: 0 0 0.5rem 0;
    }}
    
    .minimal-card p {{
        font-size: 0.875rem;
        color: {text_secondary};
        margin: 0;
        line-height: 1.5;
    }}
    
    /* ========================================
       STAT CARDS - MINIMAL DESIGN
    ======================================== */
    .stat-card {{
        background: {card_bg};
        border: 1px solid {border_color};
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        transition: all 0.2s ease;
    }}
    
    .stat-card:hover {{
        border-color: {accent};
    }}
    
    .stat-number {{
        font-size: 1.75rem;
        font-weight: 700;
        color: {text_primary};
        line-height: 1.2;
    }}
    
    .stat-label {{
        font-size: 0.75rem;
        font-weight: 500;
        color: {text_muted};
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 0.25rem;
    }}
    
    /* ========================================
       CHAT MESSAGE BUBBLES
    ======================================== */
    .message-container {{
        display: flex;
        flex-direction: column;
        gap: 1rem;
        padding: 1rem 0;
    }}
    
    .user-message {{
        background: {user_bubble_bg};
        border-radius: 18px 18px 4px 18px;
        padding: 1rem 1.25rem;
        max-width: 85%;
        align-self: flex-end;
        margin-left: auto;
    }}
    
    .user-message p {{
        color: {text_primary};
        margin: 0;
        font-size: 0.9375rem;
        line-height: 1.6;
    }}
    
    .ai-message {{
        background: {ai_bubble_bg};
        border: 1px solid {border_color};
        border-radius: 18px 18px 18px 4px;
        padding: 1rem 1.25rem;
        max-width: 85%;
        align-self: flex-start;
    }}
    
    .ai-message p {{
        color: {text_primary};
        margin: 0;
        font-size: 0.9375rem;
        line-height: 1.6;
    }}
    
    /* Generic message bubble (backward compat) */
    .message-bubble {{
        background: {ai_bubble_bg};
        border: 1px solid {border_color};
        border-radius: 12px;
        padding: 1.25rem;
        margin: 0.75rem 0;
        line-height: 1.7;
    }}
    
    .message-bubble p {{
        color: {text_primary};
        margin: 0;
    }}
    
    /* ========================================
       BUTTONS - CLEAN & MINIMAL
    ======================================== */
    .stButton > button {{
        background: {bg_tertiary} !important;
        color: {text_primary} !important;
        border: 1px solid {border_color} !important;
        border-radius: 8px !important;
        padding: 0.625rem 1.25rem !important;
        font-weight: 500 !important;
        font-size: 0.875rem !important;
        transition: all 0.2s ease !important;
        box-shadow: none !important;
    }}
    
    .stButton > button:hover {{
        background: {bg_hover} !important;
        border-color: {accent} !important;
    }}
    
    /* Primary button style */
    .stButton > button[kind="primary"],
    .stButton > button[data-baseweb="button"][kind="primary"] {{
        background: {accent} !important;
        color: #FFFFFF !important;
        border: none !important;
    }}
    
    .stButton > button[kind="primary"]:hover {{
        background: {accent_hover} !important;
    }}
    
    /* ========================================
       INPUTS & TEXTAREAS
    ======================================== */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {{
        background: {input_bg} !important;
        color: {text_primary} !important;
        border: 1px solid {border_color} !important;
        border-radius: 10px !important;
        padding: 0.75rem 1rem !important;
        font-size: 0.9375rem !important;
        transition: border-color 0.2s ease !important;
    }}
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {{
        border-color: {accent} !important;
        box-shadow: 0 0 0 2px {accent}20 !important;
    }}
    
    .stTextInput > div > div > input::placeholder,
    .stTextArea > div > div > textarea::placeholder {{
        color: {text_muted} !important;
    }}
    
    /* ========================================
       SELECT BOXES
    ======================================== */
    .stSelectbox > div > div {{
        background: {input_bg} !important;
        border: 1px solid {border_color} !important;
        border-radius: 10px !important;
    }}
    
    .stSelectbox > div > div > div {{
        color: {text_primary} !important;
    }}
    
    /* ========================================
       TABS - SUBTLE UNDERLINE STYLE
    ======================================== */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 0;
        background: transparent !important;
        border-bottom: 1px solid {border_color};
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background: transparent !important;
        border: none !important;
        border-bottom: 2px solid transparent !important;
        padding: 0.75rem 1.25rem !important;
        color: {text_secondary} !important;
        font-weight: 500 !important;
        font-size: 0.875rem !important;
        transition: all 0.2s ease !important;
    }}
    
    .stTabs [data-baseweb="tab"]:hover {{
        color: {text_primary} !important;
    }}
    
    .stTabs [aria-selected="true"] {{
        background: transparent !important;
        border-bottom: 2px solid {accent} !important;
        color: {text_primary} !important;
    }}
    
    /* ========================================
       EXPANDER - CLEAN STYLE
    ======================================== */
    .streamlit-expanderHeader {{
        background: {bg_secondary} !important;
        border: 1px solid {border_color} !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        color: {text_primary} !important;
    }}
    
    .streamlit-expanderContent {{
        background: {bg_primary} !important;
        border: 1px solid {border_color} !important;
        border-top: none !important;
        border-radius: 0 0 8px 8px !important;
    }}
    
    /* ========================================
       ALERTS - SUBTLE COLORS
    ======================================== */
    .stAlert {{
        border-radius: 10px !important;
    }}
    
    /* Success */
    .success-box, div[data-testid="stAlert"][data-baseweb="notification"][kind="positive"] {{
        background: {success_bg} !important;
        border: 1px solid {success_border} !important;
        color: {success_text} !important;
        border-radius: 10px !important;
        padding: 1rem !important;
    }}
    
    /* Warning */
    .warning-box, div[data-testid="stAlert"][data-baseweb="notification"][kind="warning"] {{
        background: {warning_bg} !important;
        border: 1px solid {warning_border} !important;
        color: {warning_text} !important;
        border-radius: 10px !important;
        padding: 1rem !important;
    }}
    
    /* Info */
    .info-box, div[data-testid="stAlert"][data-baseweb="notification"][kind="info"] {{
        background: {info_bg} !important;
        border: 1px solid {info_border} !important;
        color: {info_text} !important;
        border-radius: 10px !important;
        padding: 1rem !important;
    }}
    
    /* ========================================
       BADGES - MINIMAL PILLS
    ======================================== */
    .badge {{
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 100px;
        font-size: 0.75rem;
        font-weight: 500;
    }}
    
    .badge-primary {{
        background: {accent}15;
        color: {accent};
    }}
    
    .badge-success {{
        background: {success_bg};
        color: {success_text};
    }}
    
    .badge-muted {{
        background: {bg_tertiary};
        color: {text_muted};
    }}
    
    /* ========================================
       DIVIDERS
    ======================================== */
    .divider {{
        height: 1px;
        background: {border_color};
        margin: 1.5rem 0;
    }}
    
    hr {{
        border: none;
        height: 1px;
        background: {border_color};
        margin: 1.5rem 0;
    }}
    
    /* ========================================
       FILE UPLOADER
    ======================================== */
    .stFileUploader > div {{
        background: {bg_secondary} !important;
        border: 1px dashed {border_color} !important;
        border-radius: 10px !important;
    }}
    
    .stFileUploader > div:hover {{
        border-color: {accent} !important;
    }}
    
    /* ========================================
       RADIO BUTTONS
    ======================================== */
    .stRadio > div {{
        background: transparent !important;
    }}
    
    .stRadio label {{
        color: {text_primary} !important;
    }}
    
    /* ========================================
       CODE BLOCKS
    ======================================== */
    code {{
        background: {bg_tertiary} !important;
        color: {text_primary} !important;
        padding: 0.125rem 0.375rem !important;
        border-radius: 4px !important;
        font-size: 0.85rem !important;
    }}
    
    pre {{
        background: {bg_secondary} !important;
        border: 1px solid {border_color} !important;
        border-radius: 8px !important;
        padding: 1rem !important;
    }}
    
    /* ========================================
       SPINNERS & LOADING
    ======================================== */
    .stSpinner > div {{
        border-top-color: {accent} !important;
    }}
    
    /* ========================================
       AGENT CARDS - MINIMAL STYLE
    ======================================== */
    .agent-card {{
        background: {card_bg};
        border: 1px solid {border_color};
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
        transition: all 0.2s ease;
    }}
    
    .agent-card:hover {{
        border-color: {accent};
        transform: translateY(-2px);
    }}
    
    .agent-icon {{
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
    }}
    
    .agent-name {{
        font-weight: 600;
        font-size: 0.875rem;
        color: {text_primary};
    }}
    
    /* ========================================
       SIDEBAR HISTORY ITEMS
    ======================================== */
    .history-item {{
        background: {card_bg};
        border: 1px solid {border_color};
        border-radius: 8px;
        padding: 0.75rem;
        margin: 0.5rem 0;
        transition: all 0.2s ease;
    }}
    
    .history-item:hover {{
        border-color: {accent};
    }}
    
    .history-timestamp {{
        font-size: 0.7rem;
        color: {text_muted};
    }}
    
    .history-preview {{
        font-size: 0.8rem;
        color: {text_secondary};
        margin-top: 0.25rem;
    }}
    
    /* ========================================
       STATUS INDICATORS
    ======================================== */
    .status-online {{
        background: {success_bg};
        border: 1px solid {success_border};
        color: {success_text};
        padding: 0.375rem 0.75rem;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 500;
        text-align: center;
    }}
    
    .status-secure {{
        background: {info_bg};
        border: 1px solid {info_border};
        color: {info_text};
        padding: 0.375rem 0.75rem;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 500;
        text-align: center;
    }}
    
    /* ========================================
       HIDE STREAMLIT BRANDING
    ======================================== */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    
    header {{
        background: transparent !important;
    }}
    
    /* ========================================
       SCROLLBAR STYLING
    ======================================== */
    ::-webkit-scrollbar {{
        width: 8px;
        height: 8px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: {bg_secondary};
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: {border_color};
        border-radius: 4px;
    }}
    
    ::-webkit-scrollbar-thumb:hover {{
        background: {text_muted};
    }}
    
    /* ========================================
       RESPONSIVE ADJUSTMENTS
    ======================================== */
    @media (max-width: 768px) {{
        .user-message, .ai-message {{
            max-width: 95%;
        }}
        
        .stat-card {{
            padding: 0.75rem;
        }}
        
        .stat-number {{
            font-size: 1.5rem;
        }}
    }}
    </style>
    """
    
    return css


def apply_minimalist_theme(is_dark_mode: bool = False):
    """
    Apply the ChatGPT/Claude-style minimalist theme to the Streamlit app.
    
    Args:
        is_dark_mode: Whether to use dark mode colors
    """
    st.markdown(get_theme_css(is_dark_mode), unsafe_allow_html=True)


def render_user_message(text: str) -> str:
    """Render a user message bubble (right-aligned)."""
    return f"""
    <div class="user-message">
        <p>{text}</p>
    </div>
    """


def render_ai_message(text: str) -> str:
    """Render an AI message bubble (left-aligned)."""
    return f"""
    <div class="ai-message">
        <p>{text}</p>
    </div>
    """


def render_minimal_card(title: str, content: str, icon: str = "") -> str:
    """Render a minimal-style card."""
    icon_html = f'<span style="margin-right: 0.5rem;">{icon}</span>' if icon else ""
    return f"""
    <div class="minimal-card">
        <h3>{icon_html}{title}</h3>
        <p>{content}</p>
    </div>
    """


def render_stat_card(value: str, label: str) -> str:
    """Render a minimal stat card."""
    return f"""
    <div class="stat-card">
        <div class="stat-number">{value}</div>
        <div class="stat-label">{label}</div>
    </div>
    """


def render_agent_card(icon: str, name: str) -> str:
    """Render a minimal agent card."""
    return f"""
    <div class="agent-card">
        <div class="agent-icon">{icon}</div>
        <div class="agent-name">{name}</div>
    </div>
    """


def render_history_item(timestamp: str, preview: str, mode_icon: str = "💬") -> str:
    """Render a sidebar history item."""
    return f"""
    <div class="history-item">
        <div class="history-timestamp">{mode_icon} {timestamp}</div>
        <div class="history-preview">{preview}</div>
    </div>
    """


# For backwards compatibility
def apply_brand_styles():
    """Apply the minimalist theme (backwards compatibility alias)."""
    apply_minimalist_theme(is_dark_mode=False)
