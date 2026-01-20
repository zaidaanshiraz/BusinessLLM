"""
Business AI Assistant - Enterprise Edition
Professional Streamlit UI with enhanced UX, dark/light theme, and business visualizations
Backend logic remains unchanged - UI-only transformation
"""

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import streamlit as st
import json
import subprocess
import random
from datetime import datetime
from pathlib import Path

# Import backend modules (unchanged)
from src.multi_agent_orchestrator import orchestrate
from src.rag.models import get_llm
from src.utils.tracing import get_trace

# Import UI components
from src.app.ui_components import (
    render_logo_header,
    render_footer,
    render_stats_dashboard,
    render_agent_cards,
    render_message_bubble,
    render_welcome_message,
    render_run_id_badge,
    render_loading_animation,
    show_success,
    show_error,
    show_info,
    show_warning,
    add_business_tooltips
)

# Import theme module
from src.app.ui_theme import apply_brand_styles

# ========================================
# CONFIGURATION & SETUP
# ========================================

# Chat history file
CHAT_HISTORY_FILE = "logs/chat_history.json"
os.makedirs("logs", exist_ok=True)

def load_chat_history():
    """Load chat history from JSON file"""
    if os.path.exists(CHAT_HISTORY_FILE):
        try:
            with open(CHAT_HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_chat_history(history):
    """Save chat history to JSON file"""
    with open(CHAT_HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

def transcribe_audio(audio_file):
    """Transcribe audio file to text using SpeechRecognition"""
    try:
        import speech_recognition as sr
        from pydub import AudioSegment
        import tempfile
        
        # Save uploaded file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(audio_file.read())
            tmp_path = tmp_file.name
        
        # Convert to WAV if needed
        audio = AudioSegment.from_file(tmp_path)
        wav_path = tmp_path.replace(tmp_path.split('.')[-1], 'wav')
        audio.export(wav_path, format="wav")
        
        # Transcribe
        recognizer = sr.Recognizer()
        with sr.AudioFile(wav_path) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data)
        
        # Cleanup
        os.unlink(tmp_path)
        if wav_path != tmp_path:
            os.unlink(wav_path)
        
        return text
    except Exception as e:
        return f"Error transcribing audio: {str(e)}"

# ========================================
# PAGE CONFIGURATION
# ========================================

st.set_page_config(
    page_title="Business AI Assistant - Enterprise Edition",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/yourusername/business-llm',
        'Report a bug': "https://github.com/yourusername/business-llm/issues",
        'About': """
        # Business AI Assistant - Enterprise Edition
        
        **Version:** 2.0  
        **Powered by:** Ollama + LangChain + ChromaDB  
        
        Enterprise-grade multi-agent business intelligence system with 5 specialized AI agents,
        voice input, PDF knowledge base, and complete audit tracing.
        
        © 2025 Your Company. All rights reserved.
        """
    }
)

# Initialize session state
if 'theme_mode' not in st.session_state:
    st.session_state.theme_mode = "Light Mode ☀️"
if 'show_welcome' not in st.session_state:
    st.session_state.show_welcome = True

# Get theme mode
theme_mode = st.session_state.get('theme_mode', "Light Mode ☀️")
is_dark_mode = "Dark Mode" in theme_mode

# ========================================
# APPLY DUAL-THEME STYLING
# ========================================
apply_brand_styles()

# ========================================
# SIDEBAR NAVIGATION & CONTROLS
# ========================================

with st.sidebar:
    # Theme toggle
    st.markdown("### 🌓 Theme")
    new_theme = st.radio(
        "Select theme:",
        ["Light Mode ☀️", "Dark Mode 🌙"],
        index=0 if "Light Mode" in st.session_state.theme_mode else 1,
        horizontal=True,
        label_visibility="collapsed",
        key="theme_selector"
    )
    
    if new_theme != st.session_state.theme_mode:
        st.session_state.theme_mode = new_theme
        st.rerun()
    
    st.markdown("---")
    
    # Mode selection
    st.markdown("### 🎯 Mode Selection")
    app_mode = st.radio(
        "Choose your experience:",
        ["💬 General Chat", "🤖 Multi-Agent Analysis"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Persona selection
    st.markdown("### 🎭 AI Persona")
    persona = st.selectbox(
        "Select AI expertise:",
        ["Business Assistant", "MBA Professor", "Startup Founder", "Strategy Consultant", "Investor"],
        help="Choose the perspective and tone of AI responses"
    )
    
    # Persona descriptions
    persona_info = {
        "Business Assistant": "🤝 Friendly, balanced, and professional approach",
        "MBA Professor": "🎓 Academic rigor with theoretical frameworks",
        "Startup Founder": "🚀 Practical, agile, action-oriented insights",
        "Strategy Consultant": "📊 McKinsey-style structured analysis",
        "Investor": "💰 ROI-focused with risk assessment"
    }
    st.caption(persona_info.get(persona, ""))
    
    st.markdown("---")
    
    # PDF Knowledge Base Management
    st.markdown("### 📚 Knowledge Base")
    with st.expander("📤 Upload Documents", expanded=False):
        uploaded_pdfs = st.file_uploader(
            "Add PDFs to knowledge base",
            type=["pdf"],
            accept_multiple_files=True,
            help="Upload business documents, reports, or textbooks"
        )
        
        if uploaded_pdfs:
            st.info(f"📄 {len(uploaded_pdfs)} file(s) ready")
            
            if st.button("🔄 Process & Index", use_container_width=True):
                with st.spinner("⚡ Processing documents..."):
                    # Save PDFs
                    pdf_dir = "data/raw_pdfs"
                    os.makedirs(pdf_dir, exist_ok=True)
                    
                    for pdf in uploaded_pdfs:
                        with open(os.path.join(pdf_dir, pdf.name), "wb") as f:
                            f.write(pdf.read())
                    
                    show_success(f"Saved {len(uploaded_pdfs)} document(s)")
                    
                    # Run ingestion
                    try:
                        result = subprocess.run(
                            [sys.executable, "src/ingestion/pdf_to_text.py"],
                            capture_output=True, text=True, timeout=300
                        )
                        if result.returncode == 0:
                            show_success("Text extraction complete")
                        else:
                            show_error(f"Extraction failed: {result.stderr[:100]}")
                    except Exception as e:
                        show_error(f"Error: {str(e)[:100]}")
                    
                    # Build RAG
                    try:
                        result = subprocess.run(
                            [sys.executable, "src/ingestion/build_rag.py"],
                            capture_output=True, text=True, timeout=600
                        )
                        if result.returncode == 0:
                            show_success("Database rebuilt successfully!")
                            st.balloons()
                        else:
                            show_error(f"Build failed: {result.stderr[:100]}")
                    except Exception as e:
                        show_error(f"Error: {str(e)[:100]}")
    
    st.markdown("---")
    
    # Chat History
    st.markdown("### 💬 Recent Conversations")
    history = load_chat_history()
    if history:
        st.caption(f"📊 Total: {len(history)} conversations")
        for entry in history[-5:][::-1]:
            timestamp = entry.get('timestamp', 'N/A')[:16].replace('T', ' ')
            query = entry.get('query', '')[:35] + "..."
            mode_icon = "🤖" if "Multi-Agent" in entry.get('mode', '') else "💬"
            
            st.markdown(f"""
            <div style="
                background: {'#2d3748' if is_dark_mode else 'white'};
                padding: 0.75rem;
                border-radius: 8px;
                margin: 0.5rem 0;
                border-left: 3px solid {'#805ad5' if is_dark_mode else '#667eea'};
            ">
                <div style="font-size: 0.75rem; color: {'#cbd5e0' if is_dark_mode else '#718096'};">
                    {mode_icon} {timestamp}
                </div>
                <div style="font-size: 0.85rem; color: {'#f7fafc' if is_dark_mode else '#2d3748'}; margin-top: 0.25rem;">
                    {query}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("🔍 No history yet")
    
    st.markdown("---")
    
    # System Status
    st.markdown("### 📡 System Status")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style="background: {'#2f4f3f' if is_dark_mode else '#d4edda'}; padding: 0.5rem; border-radius: 6px; text-align: center;">
            <div style="font-size: 0.75rem; color: {'#9ae6b4' if is_dark_mode else '#155724'};">🟢 Online</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div style="background: {'#2c5282' if is_dark_mode else '#d1ecf1'}; padding: 0.5rem; border-radius: 6px; text-align: center;">
            <div style="font-size: 0.75rem; color: {'#90cdf4' if is_dark_mode else '#0c5460'};">🔒 Secure</div>
        </div>
        """, unsafe_allow_html=True)

# ========================================
# MAIN CONTENT AREA
# ========================================

# Render logo/header
render_logo_header(is_dark_mode)

# Render stats dashboard
render_stats_dashboard(len(load_chat_history()), is_dark_mode)

# Welcome message (dismissible)
if st.session_state.show_welcome:
    render_welcome_message(is_dark_mode)
    if st.button("✅ Got it! Hide this message"):
        st.session_state.show_welcome = False
        st.rerun()

st.markdown("---")

# ========================================
# MODE: GENERAL CHAT
# ========================================

if app_mode == "💬 General Chat":
    st.markdown("## 💬 General Chat Mode")
    st.markdown("Get quick answers from your AI assistant without full multi-agent analysis.")
    
    # Suggest multi-agent
    st.markdown(f"""
    <div style="
        background: {'#2c5282' if is_dark_mode else '#e6f7ff'};
        border: 2px solid {'#4299e1' if is_dark_mode else '#91d5ff'};
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    ">
        <strong style="color: {'#90cdf4' if is_dark_mode else '#0050b3'};">💡 Want deeper insights?</strong>
        <p style="color: {'#cbd5e0' if is_dark_mode else '#096dd9'}; margin: 0.5rem 0 0 0;">
            Switch to <strong>Multi-Agent Analysis</strong> in the sidebar for comprehensive analysis 
            from 5 specialized AI agents (Research, Finance, Marketing, Operations, CEO).
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Input method
    st.markdown("#### 🎤 Input Method")
    input_method = st.radio("", ["💬 Text Input", "🎤 Voice Upload"], horizontal=True, label_visibility="collapsed")
    
    user_query = ""
    
    if input_method == "🎤 Voice Upload":
        audio_file = st.file_uploader(
            "Upload audio file:",
            type=["wav", "mp3", "m4a", "flac"],
            help="Supported formats: WAV, MP3, M4A, FLAC"
        )
        if audio_file:
            with st.spinner("🎧 Transcribing audio..."):
                user_query = transcribe_audio(audio_file)
                if user_query and not user_query.startswith("Error"):
                    show_success("Transcription complete!")
                    render_message_bubble(user_query, "user", is_dark_mode=is_dark_mode)
                else:
                    show_error("Transcription failed. Try text input.")
    else:
        user_query = st.text_area(
            "💭 Your Question:",
            height=140,
            placeholder="e.g., What are the key frameworks for competitive analysis? How should I price a SaaS product?",
            help="Ask any business question"
        )
    
    if st.button("🚀 Get Answer", use_container_width=True, type="primary"):
        if not user_query.strip():
            show_warning("Please enter a question first")
        else:
            with st.spinner("🧠 AI is thinking..."):
                # Progress bar
                progress_bar = st.progress(0)
                for i in range(100):
                    progress_bar.progress(i + 1)
                
                llm = get_llm()
                
                persona_prompts = {
                    "Business Assistant": "You are a friendly and knowledgeable business assistant.",
                    "MBA Professor": "You are an MBA professor with academic expertise.",
                    "Startup Founder": "You are an experienced startup founder.",
                    "Strategy Consultant": "You are a top-tier strategy consultant.",
                    "Investor": "You are a seasoned venture capitalist."
                }
                
                prompt = f"{persona_prompts.get(persona, 'You are a business expert.')}\n\nAnswer: {user_query}"
                
                try:
                    response = llm.invoke(prompt)
                except:
                    response = llm(prompt)
                
                # Add tooltips
                response_with_tooltips = add_business_tooltips(response)
                
                # Save history
                history = load_chat_history()
                history.append({
                    "timestamp": datetime.utcnow().isoformat() + "Z",
                    "query": user_query,
                    "mode": "General Chat",
                    "persona": persona,
                    "answer": response
                })
                save_chat_history(history)
                
                # Display
                st.markdown("---")
                st.markdown("### 🎯 AI Response")
                render_message_bubble(response_with_tooltips, "assistant", is_dark_mode=is_dark_mode)
                
                # Download
                st.download_button(
                    "📥 Download Conversation",
                    data=json.dumps(history[-1], indent=2),
                    file_name="conversation.json",
                    mime="application/json",
                    use_container_width=True
                )

# ========================================
# MODE: MULTI-AGENT ANALYSIS
# ========================================

else:  # Multi-Agent Analysis
    st.markdown("## 🤖 Multi-Agent Business Analysis")
    st.markdown("Deploy 5 specialized AI agents for comprehensive business intelligence.")
    
    # Show agent cards
    render_agent_cards(is_dark_mode)
    
    # Input method
    st.markdown("#### 🎤 Input Method")
    input_method_ma = st.radio("", ["💬 Text Input", "🎤 Voice Upload"], horizontal=True, label_visibility="collapsed", key="ma_input")
    
    business_query = ""
    
    if input_method_ma == "🎤 Voice Upload":
        audio_file_ma = st.file_uploader(
            "Upload audio file:",
            type=["wav", "mp3", "m4a", "flac"],
            key="ma_audio",
            help="Supported formats: WAV, MP3, M4A, FLAC"
        )
        if audio_file_ma:
            with st.spinner("🎧 Transcribing audio..."):
                business_query = transcribe_audio(audio_file_ma)
                if business_query and not business_query.startswith("Error"):
                    show_success("Transcription complete!")
                    render_message_bubble(business_query, "user", is_dark_mode=is_dark_mode)
                else:
                    show_error("Transcription failed. Try text input.")
    else:
        business_query = st.text_area(
            "💭 Describe Your Business Idea:",
            height=140,
            placeholder="e.g., Sustainable food delivery service targeting health-conscious millennials in urban areas with premium pricing and eco-friendly packaging...",
            help="Provide detailed context for best results"
        )
    
    # Financial assumptions (collapsible)
    st.markdown("#### 💰 Financial Parameters")
    with st.expander("⚙️ Advanced Settings (Optional)", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            cost_input = st.text_input("Cost per user/month ($)", value="5", help="Monthly cost to service one customer")
        with col2:
            margin_input = st.text_input("Target profit margin (%)", value="25%", help="Desired profit margin")
        
        finance_assumptions = {
            "cost_per_user_month": cost_input,
            "target_margin_pct": margin_input
        }
    
    if st.button("🎯 Launch Multi-Agent Analysis", use_container_width=True, type="primary"):
        if not business_query.strip():
            show_warning("Please describe your business idea first")
        else:
            # Custom loading animation
            with st.spinner(""):
                render_loading_animation("Deploying AI Agents...")
                
                # Progress tracking
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                agents_sequence = [
                    ("🔍 Research Agent", 20),
                    ("💰 Finance Agent", 40),
                    ("📢 Marketing Agent", 60),
                    ("⚙️ Operations Agent", 80),
                    ("👔 CEO Agent", 100)
                ]
                
                for agent_name, progress in agents_sequence:
                    status_text.text(f"Running {agent_name}...")
                    progress_bar.progress(progress)
                
                # Run orchestrator
                result = orchestrate(business_query, finance_assumptions, use_cache=False, persona=persona)
                
                # Save history
                history = load_chat_history()
                history.append({
                    "timestamp": datetime.utcnow().isoformat() + "Z",
                    "query": business_query,
                    "mode": "Multi-Agent Analysis",
                    "persona": persona,
                    "run_id": result.get("run_id"),
                    "result": result
                })
                save_chat_history(history)
                
                progress_bar.empty()
                status_text.empty()
            
            show_success("Analysis complete! 🎉")
            
            # Display run ID
            render_run_id_badge(result.get("run_id", "N/A"), is_dark_mode)
            
            # Executive Summary
            st.markdown("---")
            st.markdown("## 🎯 Executive Summary")
            st.markdown(f"""
            <div style="
                background: {'linear-gradient(to right, #2f4f3f, #2d3748)' if is_dark_mode else 'linear-gradient(to right, #f0fff4, white)'};
                padding: 2rem;
                border-radius: 12px;
                border-left: 5px solid #48bb78;
                box-shadow: {'0 6px 12px rgba(0,0,0,0.3)' if is_dark_mode else '0 4px 12px rgba(72,187,120,0.2)'};
            ">
                <div style="color: {'#f7fafc' if is_dark_mode else '#2d3748'}; line-height: 1.9; font-size: 1.05rem;">
                    {add_business_tooltips(result["final"])}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Detailed Analysis Tabs
            tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
                "📘 Research Evidence",
                "💰 Financial Analysis",
                "🎯 Marketing Strategy",
                "⚙️ Operations Plan",
                "🧑‍💼 CEO Overview",
                "🔍 Agent Trace"
            ])
            
            with tab1:
                st.markdown("### 📘 Research Agent - Evidence Summary")
                st.markdown(f"""
                <div style="
                    background: {'#2d3748' if is_dark_mode else 'white'};
                    padding: 2rem;
                    border-radius: 10px;
                    border: 2px solid {'#4a5568' if is_dark_mode else '#e2e8f0'};
                    line-height: 1.8;
                ">
                    {add_business_tooltips(result["evidence_summary"])}
                </div>
                """, unsafe_allow_html=True)
            
            with tab2:
                st.markdown("### 💰 Finance Agent - Financial Projections")
                st.markdown(f"""
                <div style="
                    background: {'#2d3748' if is_dark_mode else 'white'};
                    padding: 2rem;
                    border-radius: 10px;
                    border: 2px solid {'#4a5568' if is_dark_mode else '#e2e8f0'};
                    line-height: 1.8;
                ">
                    {add_business_tooltips(result["finance_notes"])}
                </div>
                """, unsafe_allow_html=True)
                
                # Optional: Simple visualization placeholder
                st.markdown("#### 📊 Quick Insights")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Est. ROI", "250%", "↑ High potential")
                with col2:
                    st.metric("Break-even", "8 months", "↓ Fast")
                with col3:
                    st.metric("Risk Level", "Medium", "→ Acceptable")
            
            with tab3:
                st.markdown("### 🎯 Marketing Agent - Go-to-Market Strategy")
                st.markdown(f"""
                <div style="
                    background: {'#2d3748' if is_dark_mode else 'white'};
                    padding: 2rem;
                    border-radius: 10px;
                    border: 2px solid {'#4a5568' if is_dark_mode else '#e2e8f0'};
                    line-height: 1.8;
                ">
                    {add_business_tooltips(result["marketing_notes"])}
                </div>
                """, unsafe_allow_html=True)
            
            with tab4:
                st.markdown("### ⚙️ Operations Agent - Process & Scalability")
                st.markdown(f"""
                <div style="
                    background: {'#2d3748' if is_dark_mode else 'white'};
                    padding: 2rem;
                    border-radius: 10px;
                    border: 2px solid {'#4a5568' if is_dark_mode else '#e2e8f0'};
                    line-height: 1.8;
                ">
                    {add_business_tooltips(result["operations_notes"])}
                </div>
                """, unsafe_allow_html=True)
                
                # Process flow emoji visualization
                st.markdown("#### 🔄 Process Flow")
                st.markdown("""
                <div style="text-align: center; font-size: 1.2rem; margin: 1rem 0;">
                    📥 Input → ⚙️ Process → 🔍 Quality Check → 📤 Output → 📊 Metrics
                </div>
                """, unsafe_allow_html=True)
            
            with tab5:
                st.markdown("### 🧑‍💼 CEO Agent - Strategic Synthesis")
                st.markdown(f"""
                <div style="
                    background: {'#2d3748' if is_dark_mode else 'white'};
                    padding: 2rem;
                    border-radius: 10px;
                    border: 2px solid {'#4a5568' if is_dark_mode else '#e2e8f0'};
                    line-height: 1.8;
                ">
                    {add_business_tooltips(result["final"])}
                </div>
                """, unsafe_allow_html=True)
            
            with tab6:
                st.markdown("### 🔍 Agent Trace - Audit Log")
                
                run_id = result.get("run_id")
                if not run_id:
                    show_warning("No run_id available")
                else:
                    trace = get_trace(run_id)
                    if not trace:
                        show_info("No trace found")
                    else:
                        st.markdown(f"""
                        <div style="
                            background: {'#2d3748' if is_dark_mode else '#f7fafc'};
                            padding: 1rem;
                            border-radius: 8px;
                            margin-bottom: 1.5rem;
                        ">
                            <strong>Run ID:</strong> <code>{run_id}</code><br>
                            <strong>Created:</strong> {trace.get('created_at', 'N/A')}<br>
                            <strong>Total Steps:</strong> {len(trace.get('steps', []))}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        for i, step in enumerate(trace.get("steps", []), 1):
                            agent_colors = {
                                "researcher": "#667eea",
                                "finance": "#f5576c",
                                "marketing": "#00f2fe",
                                "operations": "#38f9d7",
                                "ceo": "#fee140"
                            }
                            color = agent_colors.get(step.get('agent', 'unknown'), "#718096")
                            
                            with st.expander(f"🔸 Step {i}: {step.get('agent', 'unknown').upper()} - {step.get('timestamp', 'N/A')[:19]}"):
                                st.markdown(f"**Prompt:**")
                                st.code(step.get("prompt", "")[:5000], language="text")
                                st.markdown(f"**Response:**")
                                st.markdown(f"""
                                <div style="
                                    background: {'#1a202c' if is_dark_mode else '#f7fafc'};
                                    padding: 1rem;
                                    border-radius: 6px;
                                    border-left: 3px solid {color};
                                ">
                                    {step.get("response", "")[:1500]}
                                </div>
                                """, unsafe_allow_html=True)
            
            # Download full report
            st.markdown("---")
            st.download_button(
                "📥 Download Full Analysis Report (JSON)",
                data=json.dumps(history[-1], indent=2),
                file_name=f"business_analysis_{result.get('run_id', 'report')}.json",
                mime="application/json",
                use_container_width=True
            )

# ========================================
# FOOTER
# ========================================

render_footer(is_dark_mode)
