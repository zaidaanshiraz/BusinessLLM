"""
UI Components for Business AI Assistant
Professional, reusable UI elements for enterprise-grade interface
"""

import streamlit as st
from datetime import datetime

# ========================================
# BRANDING & LAYOUT COMPONENTS
# ========================================

def render_logo_header(is_dark_mode=False):
    """Render professional header with logo and branding"""
    gradient_start = "#3C6382" if is_dark_mode else "#0A3D62"
    gradient_end = "#82CCDD" if is_dark_mode else "#3C6382"
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, {gradient_start} 0%, {gradient_end} 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: {'0 8px 16px rgba(0,0,0,0.4)' if is_dark_mode else '0 4px 12px rgba(10,61,98,0.25)'};
    ">
        <div style="font-size: 3.5rem; margin-bottom: 0.5rem;">🎯</div>
        <h1 style="
            color: white;
            font-size: 2.75rem;
            font-weight: 800;
            font-family: 'Poppins', sans-serif;
            margin: 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            letter-spacing: -0.5px;
        ">Business AI Assistant</h1>
        <p style="
            color: rgba(255,255,255,0.95);
            font-size: 1.15rem;
            margin-top: 0.75rem;
            font-weight: 500;
            font-family: 'Inter', sans-serif;
        ">Enterprise Multi-Agent Intelligence Platform</p>
        <div style="
            margin-top: 1.25rem;
            display: flex;
            justify-content: center;
            gap: 1.5rem;
            flex-wrap: wrap;
        ">
            <span style="
                background: rgba(255,255,255,0.25);
                padding: 0.5rem 1rem;
                border-radius: 20px;
                color: white;
                font-size: 0.9rem;
                font-weight: 600;
                font-family: 'Inter', sans-serif;
                backdrop-filter: blur(10px);
            ">🤖 5 AI Agents</span>
            <span style="
                background: rgba(255,255,255,0.25);
                padding: 0.5rem 1rem;
                border-radius: 20px;
                color: white;
                font-size: 0.9rem;
                font-weight: 600;
                font-family: 'Inter', sans-serif;
                backdrop-filter: blur(10px);
            ">🔒 100% Private</span>
            <span style="
                background: rgba(255,255,255,0.25);
                padding: 0.5rem 1rem;
                border-radius: 20px;
                color: white;
                font-size: 0.9rem;
                font-weight: 600;
                font-family: 'Inter', sans-serif;
                backdrop-filter: blur(10px);
            ">⚡ Local AI</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_footer(is_dark_mode=False):
    """Render professional footer with attribution"""
    text_color = "#cbd5e0" if is_dark_mode else "#718096"
    border_color = "#4a5568" if is_dark_mode else "#e2e8f0"
    
    st.markdown(f"""
    <div style="
        margin-top: 4rem;
        padding-top: 2rem;
        border-top: 2px solid {border_color};
        text-align: center;
        color: {text_color};
    ">
        <p style="font-size: 0.9rem; margin-bottom: 0.5rem;">
            <strong>Business AI Assistant</strong> v2.0 Enterprise Edition
        </p>
        <p style="font-size: 0.85rem; margin-bottom: 0.75rem;">
            Powered by Ollama • LangChain • ChromaDB • Streamlit
        </p>
        <p style="font-size: 0.8rem; opacity: 0.8;">
            Built with ❤️ by Your Team • <a href="https://github.com/yourusername/business-llm" 
            style="color: {text_color}; text-decoration: none;">GitHub</a> • 
            © {datetime.now().year}
        </p>
    </div>
    """, unsafe_allow_html=True)


# ========================================
# STATS & METRICS COMPONENTS
# ========================================

def render_stats_dashboard(total_conversations, is_dark_mode=False):
    """Render stats cards in dashboard style"""
    card_bg = "#1c2128" if is_dark_mode else "#ffffff"
    border_color = "#30363d" if is_dark_mode else "#e2e8f0"
    shadow = "0 4px 6px rgba(0,0,0,0.4)" if is_dark_mode else "0 2px 8px rgba(10,61,98,0.1)"
    
    col1, col2, col3, col4 = st.columns(4)
    
    stats = [
        ("🤖", "5", "AI Agents", "#0A3D62"),
        ("📚", "800+", "Documents", "#3C6382"),
        ("💬", str(total_conversations), "Conversations", "#82CCDD"),
        ("🔒", "100%", "Private", "#1DD1A1")
    ]
    
    for col, (icon, number, label, color) in zip([col1, col2, col3, col4], stats):
        with col:
            st.markdown(f"""
            <div style="
                background: {card_bg};
                padding: 1.5rem;
                border-radius: 12px;
                text-align: center;
                box-shadow: {shadow};
                border: 2px solid {border_color};
                transition: all 0.3s;
            " onmouseover="this.style.transform='translateY(-5px)'; this.style.borderColor='{color}'" 
               onmouseout="this.style.transform='translateY(0)'; this.style.borderColor='{border_color}'">
                <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">{icon}</div>
                <div style="
                    font-size: 2.25rem;
                    font-weight: 700;
                    font-family: 'Poppins', sans-serif;
                    background: linear-gradient(135deg, {color} 0%, {color}cc 100%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                    margin-bottom: 0.5rem;
                ">{number}</div>
                <div style="
                    font-size: 0.9rem;
                    color: {'#8b949e' if is_dark_mode else '#4a5568'};
                    font-weight: 500;
                    font-family: 'Inter', sans-serif;
                ">{label}</div>
            </div>
            """, unsafe_allow_html=True)


# ========================================
# AGENT VISUALIZATION COMPONENTS
# ========================================

def render_agent_cards(is_dark_mode=False):
    """Render agent showcase with gradient cards"""
    agents = [
        ("🔍", "Research Agent", "#0A3D62", "#3C6382", "Evidence gathering from 800+ documents"),
        ("💰", "Finance Agent", "#1DD1A1", "#3C6382", "Pricing, ROI, and financial projections"),
        ("📢", "Marketing Agent", "#82CCDD", "#3C6382", "STP analysis and go-to-market strategy"),
        ("⚙️", "Operations Agent", "#FFC312", "#82CCDD", "Process optimization and scalability"),
        ("👔", "CEO Agent", "#0A3D62", "#82CCDD", "Strategic synthesis and recommendations")
    ]
    
    st.markdown(f"""
    <div style="
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin: 1.5rem 0;
    ">
    """, unsafe_allow_html=True)
    
    for icon, name, color1, color2, desc in agents:
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, {color1} 0%, {color2} 100%);
            color: white;
            padding: 1.25rem;
            border-radius: 12px;
            text-align: center;
            box-shadow: {'0 6px 12px rgba(0,0,0,0.4)' if is_dark_mode else '0 4px 10px rgba(10,61,98,0.2)'};
            transition: all 0.3s;
        " onmouseover="this.style.transform='translateY(-8px) scale(1.02)'; this.style.boxShadow='0 12px 24px rgba(0,0,0,0.3)'" 
           onmouseout="this.style.transform='translateY(0) scale(1)'; this.style.boxShadow='{'0 6px 12px rgba(0,0,0,0.4)' if is_dark_mode else '0 4px 10px rgba(10,61,98,0.2)'}'">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">{icon}</div>
            <div style="font-weight: 700; font-size: 1.05rem; margin-bottom: 0.5rem; font-family: 'Poppins', sans-serif;">{name}</div>
            <div style="font-size: 0.8rem; opacity: 0.95; line-height: 1.4; font-family: 'Inter', sans-serif;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)


# ========================================
# MESSAGE & CHAT COMPONENTS
# ========================================

def render_message_bubble(message, role="assistant", timestamp=None, is_dark_mode=False):
    """Render chat message in professional bubble"""
    card_bg = "#1c2128" if is_dark_mode else "#ffffff"
    text_color = "#c9d1d9" if is_dark_mode else "#1E272E"
    shadow = "0 4px 6px rgba(0,0,0,0.4)" if is_dark_mode else "0 2px 8px rgba(10,61,98,0.1)"
    
    if role == "user":
        border_color = "#82CCDD"
        icon = "👤"
        label = "You"
    else:
        border_color = "#0A3D62"
        icon = "🤖"
        label = "AI Assistant"
    
    timestamp_str = timestamp if timestamp else datetime.now().strftime("%H:%M:%S")
    
    st.markdown(f"""
    <div style="
        background: {card_bg};
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: {shadow};
        border-left: 5px solid {border_color};
    ">
        <div style="display: flex; align-items: center; margin-bottom: 0.75rem;">
            <span style="font-size: 1.5rem; margin-right: 0.5rem;">{icon}</span>
            <strong style="color: {text_color}; font-size: 0.95rem; font-family: 'Poppins', sans-serif;">{label}</strong>
            <span style="margin-left: auto; color: {'#8b949e' if is_dark_mode else '#4a5568'}; font-size: 0.8rem; font-family: 'Inter', sans-serif;">
                🕒 {timestamp_str}
            </span>
        </div>
        <div style="color: {text_color}; line-height: 1.7; font-size: 1rem; font-family: 'Inter', sans-serif;">
            {message}
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_welcome_message(is_dark_mode=False):
    """Render onboarding welcome message"""
    card_bg = "#1c2128" if is_dark_mode else "#ffffff"
    text_color = "#c9d1d9" if is_dark_mode else "#1E272E"
    border_color = "#1DD1A1"
    
    st.markdown(f"""
    <div style="
        background: {card_bg};
        padding: 2rem;
        border-radius: 16px;
        margin: 1.5rem 0;
        border: 3px solid {border_color};
        box-shadow: {'0 6px 12px rgba(0,0,0,0.4)' if is_dark_mode else '0 4px 10px rgba(29,209,161,0.2)'};
    ">
        <h2 style="color: {text_color}; margin-top: 0; font-size: 1.75rem; font-family: 'Poppins', sans-serif;">
            👋 Welcome to Business AI Assistant!
        </h2>
        <p style="color: {'#8b949e' if is_dark_mode else '#4a5568'}; font-size: 1.05rem; line-height: 1.7; font-family: 'Inter', sans-serif;">
            Your enterprise-grade AI platform for comprehensive business analysis. Here's what you can do:
        </p>
        <ul style="color: {text_color}; font-size: 1rem; line-height: 1.8; margin-left: 1.5rem; font-family: 'Inter', sans-serif;">
            <li><strong style="font-family: 'Poppins', sans-serif;">💬 General Chat</strong> - Quick answers to business questions</li>
            <li><strong style="font-family: 'Poppins', sans-serif;">🤖 Multi-Agent Analysis</strong> - Deep dive with 5 specialized AI agents</li>
            <li><strong style="font-family: 'Poppins', sans-serif;">🎭 5 Personas</strong> - Choose your AI's expertise (Professor, Founder, Consultant, etc.)</li>
            <li><strong style="font-family: 'Poppins', sans-serif;">📚 PDF Upload</strong> - Add your documents to the knowledge base</li>
            <li><strong style="font-family: 'Poppins', sans-serif;">🎤 Voice Input</strong> - Upload audio for transcription</li>
            <li><strong style="font-family: 'Poppins', sans-serif;">🔍 Trace Viewer</strong> - Audit every AI decision step-by-step</li>
        </ul>
        <div style="
            margin-top: 1.5rem;
            padding: 1rem;
            background: {'#0d1117' if is_dark_mode else '#F8F9FA'};
            border-radius: 8px;
            border-left: 4px solid #82CCDD;
        ">
            <strong style="color: {text_color}; font-family: 'Poppins', sans-serif;">💡 Pro Tip:</strong>
            <span style="color: {'#8b949e' if is_dark_mode else '#4a5568'}; margin-left: 0.5rem; font-family: 'Inter', sans-serif;">
                Start with General Chat for quick insights, then use Multi-Agent for comprehensive analysis!
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ========================================
# UTILITY COMPONENTS
# ========================================

def render_run_id_badge(run_id, is_dark_mode=False):
    """Render copyable run ID badge"""
    bg_color = "#2c5282" if is_dark_mode else "#d1ecf1"
    text_color = "#90cdf4" if is_dark_mode else "#0c5460"
    
    st.markdown(f"""
    <div style="
        background: {bg_color};
        border: 1px solid {'#4299e1' if is_dark_mode else '#bee5eb'};
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    ">
        <div style="display: flex; align-items: center; justify-content: space-between;">
            <div>
                <strong style="color: {text_color};">📊 Analysis Session ID:</strong>
                <code style="
                    background: {'#1a202c' if is_dark_mode else '#f7fafc'};
                    padding: 0.25rem 0.75rem;
                    border-radius: 4px;
                    margin-left: 0.5rem;
                    color: {text_color};
                    font-family: monospace;
                ">{run_id}</code>
            </div>
        </div>
        <small style="color: {text_color}; opacity: 0.8; display: block; margin-top: 0.5rem;">
            All agent interactions logged for audit purposes • View in Trace tab
        </small>
    </div>
    """, unsafe_allow_html=True)
    
    # Add copy button
    if st.button("📋 Copy Run ID", key=f"copy_{run_id}", use_container_width=True):
        st.toast(f"✅ Copied: {run_id}", icon="📋")


def render_loading_animation(message="Processing..."):
    """Render custom loading animation"""
    st.markdown(f"""
    <div style="text-align: center; padding: 2rem;">
        <div style="
            font-size: 3rem;
            animation: pulse 1.5s ease-in-out infinite;
        ">🤖</div>
        <p style="margin-top: 1rem; font-size: 1.1rem; color: #667eea; font-weight: 600;">
            {message}
        </p>
    </div>
    <style>
        @keyframes pulse {{
            0%, 100% {{ transform: scale(1); opacity: 1; }}
            50% {{ transform: scale(1.1); opacity: 0.8; }}
        }}
    </style>
    """, unsafe_allow_html=True)


def render_tooltip(term, definition):
    """Render inline tooltip for business terms"""
    return f"""
    <span style="
        border-bottom: 2px dotted #667eea;
        cursor: help;
        position: relative;
    " title="{definition}">{term}</span>
    """


# ========================================
# BUSINESS TERM TOOLTIPS
# ========================================

BUSINESS_TERMS = {
    "STP": "Segmentation, Targeting, Positioning - A strategic marketing framework",
    "ROI": "Return on Investment - Measure of profitability relative to cost",
    "RAG": "Retrieval-Augmented Generation - AI technique using external knowledge",
    "GTM": "Go-to-Market - Strategy for launching products/services",
    "4Ps": "Product, Price, Place, Promotion - Marketing mix framework",
    "Porter's 5 Forces": "Strategic analysis of competitive environment",
    "CAC": "Customer Acquisition Cost - Cost to acquire one customer",
    "LTV": "Lifetime Value - Total revenue from a customer relationship",
    "Churn": "Customer attrition rate - percentage leaving service",
    "EBITDA": "Earnings Before Interest, Taxes, Depreciation, Amortization"
}


def add_business_tooltips(text):
    """Add tooltips to business terms in text"""
    for term, definition in BUSINESS_TERMS.items():
        if term in text:
            text = text.replace(term, render_tooltip(term, definition))
    return text


# ========================================
# SUCCESS/ERROR NOTIFICATIONS
# ========================================

def show_success(message, icon="✅"):
    """Show success notification"""
    st.success(f"{icon} {message}", icon=icon)


def show_error(message, icon="❌"):
    """Show error notification"""
    st.error(f"{icon} {message}", icon=icon)


def show_info(message, icon="ℹ️"):
    """Show info notification"""
    st.info(f"{icon} {message}", icon=icon)


def show_warning(message, icon="⚠️"):
    """Show warning notification"""
    st.warning(f"{icon} {message}", icon=icon)
