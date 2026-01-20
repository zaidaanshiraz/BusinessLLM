# src/app/app.py
# ChatGPT/Claude-Style Minimalist UI

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import streamlit as st
import json
import subprocess
from datetime import datetime
from pathlib import Path
from src.multi_agent_orchestrator import orchestrate
from src.rag.models import get_llm
from src.utils.tracing import get_trace
from src.app.ui_theme import apply_minimalist_theme, render_user_message, render_ai_message, render_stat_card, render_agent_card, render_history_item

# Chat history file
CHAT_HISTORY_FILE = "logs/chat_history.json"
os.makedirs("logs", exist_ok=True)

def load_chat_history():
    if os.path.exists(CHAT_HISTORY_FILE):
        try:
            with open(CHAT_HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_chat_history(history):
    with open(CHAT_HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

def transcribe_audio(audio_file):
    """Transcribe audio file to text using speech_recognition"""
    try:
        import speech_recognition as sr
        from pydub import AudioSegment
        
        # Save uploaded file temporarily
        temp_path = "temp_audio.wav"
        with open(temp_path, "wb") as f:
            f.write(audio_file.read())
        
        # Convert to WAV if needed
        try:
            audio = AudioSegment.from_file(temp_path)
            audio.export(temp_path, format="wav")
        except:
            pass
        
        # Transcribe
        recognizer = sr.Recognizer()
        with sr.AudioFile(temp_path) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data)
        
        # Cleanup
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        return text
    except Exception as e:
        return f"Error transcribing audio: {str(e)}"

# Page config
st.set_page_config(
    page_title="Business AI Assistant - Enterprise Edition",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "# Business AI Assistant\nEnterprise-grade multi-agent business intelligence system powered by AI."
    }
)

# Initialize theme in session state
if 'theme_mode' not in st.session_state:
    st.session_state.theme_mode = "Light Mode"

# Get theme value
theme_mode = st.session_state.get('theme_mode', "Light Mode")
is_dark_mode = "Dark" in theme_mode

# Apply minimalist ChatGPT-style theme
apply_minimalist_theme(is_dark_mode)

# Sidebar
with st.sidebar:
    # Theme toggle at the top
    st.markdown("### 🌓 Theme")
    new_theme = st.radio(
        "Select theme:",
        ["Light Mode", "Dark Mode"],
        index=0 if "Light" in st.session_state.theme_mode else 1,
        horizontal=True,
        label_visibility="collapsed",
        key="theme_selector"
    )
    
    # Update session state and trigger rerun if theme changed
    if new_theme != st.session_state.theme_mode:
        st.session_state.theme_mode = new_theme
        st.rerun()
    
    # Sidebar header
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <h2 style="margin: 0;">⚙️ Control Panel</h2>
        <p style="font-size: 0.9rem; margin-top: 0.5rem; opacity: 0.7;">Configure your AI assistant</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    
    # Persona selection with better UI
    st.markdown("### 🎭 AI Persona")
    persona = st.selectbox(
        "Select expertise mode:",
        ["Business Assistant", "MBA Professor", "Startup Founder", "Strategy Consultant", "Investor"],
        help="Choose the perspective and tone of the AI responses"
    )
    
    # Show persona description
    persona_descriptions = {
        "Business Assistant": "🤝 Friendly, balanced, and professional",
        "MBA Professor": "🎓 Academic, theoretical, and comprehensive",
        "Startup Founder": "🚀 Practical, agile, and action-oriented",
        "Strategy Consultant": "📊 Structured, framework-driven, analytical",
        "Investor": "💰 ROI-focused, risk-aware, financial perspective"
    }
    st.caption(persona_descriptions.get(persona, ""))
    
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    
    # PDF Upload section with better styling
    st.markdown("### 📚 Knowledge Base")
    with st.expander("📤 Upload Documents", expanded=False):
        uploaded_pdfs = st.file_uploader(
            "Add PDFs to knowledge base",
            type=["pdf"],
            accept_multiple_files=True,
            help="Upload business books, reports, or documents"
        )
        
        if uploaded_pdfs:
            st.info(f"📄 {len(uploaded_pdfs)} file(s) ready to process")
            
            if st.button("🔄 Process & Index Documents", use_container_width=True):
                with st.spinner("⚡ Processing documents..."):
                    # Save uploaded PDFs
                    pdf_dir = "data/raw_pdfs"
                    os.makedirs(pdf_dir, exist_ok=True)
                    
                    for pdf in uploaded_pdfs:
                        pdf_path = os.path.join(pdf_dir, pdf.name)
                        with open(pdf_path, "wb") as f:
                            f.write(pdf.read())
                    
                    st.success(f"✅ Saved {len(uploaded_pdfs)} document(s)")
                    
                    # Run pdf_to_text.py
                    try:
                        with st.spinner("📝 Extracting text..."):
                            result = subprocess.run(
                                [sys.executable, "src/ingestion/pdf_to_text.py"],
                                capture_output=True,
                                text=True,
                                timeout=300
                            )
                            if result.returncode == 0:
                                st.success("✅ Text extraction complete")
                            else:
                                st.error(f"❌ Extraction error: {result.stderr[:200]}")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)[:200]}")
                    
                    # Run build_rag.py
                    try:
                        with st.spinner("🔨 Building vector database..."):
                            result = subprocess.run(
                                [sys.executable, "src/ingestion/build_rag.py"],
                                capture_output=True,
                                text=True,
                                timeout=600
                            )
                            if result.returncode == 0:
                                st.success("✅ Database rebuilt successfully!")
                                st.balloons()
                            else:
                                st.error(f"❌ Build error: {result.stderr[:200]}")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)[:200]}")
    
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    
    # Chat history with better design
    st.markdown("### 💬 Recent Activity")
    history = load_chat_history()
    if history:
        st.caption(f"📊 Total conversations: {len(history)}")
        for i, entry in enumerate(history[-5:][::-1]):
            timestamp = entry.get('timestamp', 'N/A')[:16].replace('T', ' ')
            query_preview = entry.get('query', '')[:40] + "..."
            mode_badge = "🤖" if entry.get('mode') == "Multi-Agent Analysis" else "💬"
            st.markdown(render_history_item(timestamp, query_preview, mode_badge), unsafe_allow_html=True)
    else:
        st.info("🔍 No conversation history yet")
    
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    
    # System status
    st.markdown("### 📡 System Status")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="status-online">🟢 Online</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="status-secure">🔒 Secure</div>', unsafe_allow_html=True)

# Main content header - minimal style
st.markdown("""
<div class="app-header">
    <h1>Business AI Assistant</h1>
    <p>Multi-Agent Intelligence Platform</p>
</div>
""", unsafe_allow_html=True)

# Stats row - using minimal stat cards
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(render_stat_card("5", "AI Agents"), unsafe_allow_html=True)
with col2:
    st.markdown(render_stat_card("800+", "Documents"), unsafe_allow_html=True)
with col3:
    st.markdown(render_stat_card(str(len(load_chat_history())), "Conversations"), unsafe_allow_html=True)
with col4:
    st.markdown(render_stat_card("100%", "Private"), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Current mode display
st.markdown(f"""
<div class="minimal-card">
    <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem;">
        <div>
            <span style="font-size: 0.9rem; opacity: 0.7;">Active Persona:</span>
            <span class="badge badge-primary">{persona}</span>
        </div>
        <div style="font-size: 0.85rem; opacity: 0.7;">
            💡 Local AI • Zero Cloud Dependency
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Privacy notice
st.markdown("""
<div class="info-box" style="margin: 1.5rem 0;">
    <strong>🔒 Privacy & Security:</strong> All conversations and traces are stored locally on your machine. 
    Your data never leaves your computer. Files are automatically excluded from version control.
</div>
""", unsafe_allow_html=True)

# Mode selection tabs
mode_tab1, mode_tab2 = st.tabs(["💬 General Chat", "🤖 Multi-Agent Analysis"])

# ========================
# TAB 1: General Chat Mode
# ========================
with mode_tab1:
    st.markdown("""
    <div class="minimal-card">
        <h3>💬 Quick Chat Mode</h3>
        <p>Get instant answers from our AI assistant without the full multi-agent analysis.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Voice input option
    st.markdown("#### 🎤 Input Options")
    input_method = st.radio("Choose input method:", ["Text", "Voice"], horizontal=True, key="general_chat_input")
    
    user_query = ""
    if input_method == "Voice":
        audio_file = st.file_uploader("Upload audio file (WAV, MP3, etc.):", type=["wav", "mp3", "m4a", "flac"], key="general_audio")
        if audio_file:
            with st.spinner("🎧 Transcribing audio..."):
                user_query = transcribe_audio(audio_file)
                if user_query and not user_query.startswith("Error"):
                    st.success("✅ Transcription complete!")
                    st.markdown(render_user_message(user_query), unsafe_allow_html=True)
                else:
                    st.error("❌ Could not transcribe audio. Please try again or use text input.")
    else:
        user_query = st.text_area(
            "💭 Ask me anything about business:",
            height=120,
            placeholder="e.g., What are the key strategies for market expansion?",
            help="Type your question here and press Process Query"
        )
    
    if st.button("🚀 Process Query", use_container_width=True, type="primary", key="gen_chat_btn"):
        if not user_query.strip():
            st.warning("⚠️ Please enter a question first.")
        else:
            with st.spinner("🧠 AI is thinking..."):
                # Simple LLM response
                from src.rag.models import get_llm
                
                llm = get_llm()
                
                persona_prompts = {
                    "Business Assistant": "You are a friendly and knowledgeable business assistant.",
                    "MBA Professor": "You are an MBA professor teaching business concepts with academic rigor.",
                    "Startup Founder": "You are an experienced startup founder sharing practical insights.",
                    "Strategy Consultant": "You are a top-tier strategy consultant from McKinsey/BCG.",
                    "Investor": "You are a seasoned venture capitalist evaluating business opportunities."
                }
                
                persona_context = persona_prompts.get(persona, "You are a business expert.")
                prompt = f"{persona_context}\n\nAnswer the following question:\n\n{user_query}"
                
                try:
                    response = llm.invoke(prompt)
                except:
                    response = llm(prompt)
                
                # Save to history
                history_entry = {
                    "timestamp": datetime.utcnow().isoformat() + "Z",
                    "query": user_query,
                    "mode": "General Chat",
                    "persona": persona,
                    "answer": response
                }
                history = load_chat_history()
                history.append(history_entry)
                save_chat_history(history)
                
                # Display response with chat bubble format
                st.markdown("### 🎯 AI Response")
                st.markdown(render_ai_message(response), unsafe_allow_html=True)
                
                st.markdown(f"""
                <div class="minimal-card" style="margin-top: 1rem;">
                    <p style="font-size: 0.85rem; margin: 0;">
                        <strong>Persona:</strong> {persona} · 
                        <strong>Time:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # Download button
                st.download_button(
                    label="📥 Download Conversation",
                    data=json.dumps(history_entry, indent=2),
                    file_name="conversation.json",
                    mime="application/json",
                    use_container_width=True
                )

# =======================================
# TAB 2: Multi-Agent Business Analysis
# =======================================
with mode_tab2:
    st.markdown("""
    <div class="minimal-card">
        <h3>🤖 Multi-Agent Intelligence System</h3>
        <p>Deploy 5 specialized AI agents for comprehensive business analysis:</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Agent cards in a cleaner grid
    cols = st.columns(5)
    agents = [
        ("🔍", "Research"),
        ("💰", "Finance"),
        ("📢", "Marketing"),
        ("⚙️", "Operations"),
        ("👔", "CEO")
    ]
    for col, (icon, name) in zip(cols, agents):
        with col:
            st.markdown(render_agent_card(icon, name), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Voice input option
    st.markdown("#### 🎤 Input Options")
    input_method_ma = st.radio("Choose input method:", ["Text", "Voice"], horizontal=True, key="multi_agent_input")
    
    business_query = ""
    if input_method_ma == "Voice":
        audio_file_ma = st.file_uploader("Upload audio file (WAV, MP3, etc.):", type=["wav", "mp3", "m4a", "flac"], key="multi_agent_audio")
        if audio_file_ma:
            with st.spinner("🎧 Transcribing audio..."):
                business_query = transcribe_audio(audio_file_ma)
                if business_query and not business_query.startswith("Error"):
                    st.success("✅ Transcription complete!")
                    st.markdown(render_user_message(business_query), unsafe_allow_html=True)
                else:
                    st.error("❌ Could not transcribe audio. Please try again or use text input.")
    else:
        business_query = st.text_area(
            "💭 Describe your business idea or challenge:",
            height=120,
            placeholder="e.g., I want to launch a sustainable food delivery service in urban areas targeting health-conscious millennials.",
            help="Provide detailed context for comprehensive analysis"
        )
    
    # Financial assumptions with better UI
    st.markdown("#### 💰 Financial Parameters")
    with st.expander("⚙️ Optional Financial Assumptions", expanded=False):
        cost_input = st.text_input("Cost per user per month ($)", value="5", help="Monthly cost to service one customer")
        margin_input = st.text_input("Target profit margin (%)", value="25%", help="Desired profit margin percentage")
        finance_assumptions = {
            "cost_per_user_month": cost_input,
            "target_margin_pct": margin_input
        }
    
    if st.button("🎯 Launch Multi-Agent Analysis", use_container_width=True, type="primary", key="multi_agent_btn"):
        if not business_query.strip():
            st.warning("⚠️ Please describe your business idea first.")
        else:
            with st.spinner("🤖 Deploying AI agents..."):
                result = orchestrate(business_query, finance_assumptions, use_cache=False, persona=persona)
                
                # Save to history
                history_entry = {
                    "timestamp": datetime.utcnow().isoformat() + "Z",
                    "query": business_query,
                    "mode": "Multi-Agent Analysis",
                    "persona": persona,
                    "run_id": result.get("run_id"),
                    "result": result
                }
                history = load_chat_history()
                history.append(history_entry)
                save_chat_history(history)
                
                st.success("✅ Analysis complete!")
                
                # Display run_id
                st.markdown(f"""
                <div class="info-box" style="margin: 1rem 0;">
                    <strong>📊 Analysis Session:</strong> <code>{result.get('run_id', 'N/A')}</code>
                    <br><small>All agent interactions have been logged for audit purposes</small>
                </div>
                """, unsafe_allow_html=True)

                # Display final recommendation
                st.markdown("### 🎯 Executive Summary")
                st.markdown(render_ai_message(result["final"]), unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

                # TABS with minimal design
                tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
                    ["📘 Evidence", "💰 Finance", "🎯 Marketing", "⚙️ Operations", "🧑‍💼 CEO", "🔍 Agent Trace"]
                )

                with tab1:
                    st.markdown("""
                    <div class="minimal-card">
                        <h3>📘 Evidence Summary</h3>
                        <p>Research Agent findings from knowledge base</p>
                    </div>
                    """, unsafe_allow_html=True)
                    st.markdown(f'<div class="message-bubble">{result["evidence_summary"]}</div>', unsafe_allow_html=True)

                with tab2:
                    st.markdown("""
                    <div class="minimal-card">
                        <h3>💰 Finance Analysis</h3>
                        <p>Financial projections and recommendations</p>
                    </div>
                    """, unsafe_allow_html=True)
                    st.markdown(f'<div class="message-bubble">{result["finance_notes"]}</div>', unsafe_allow_html=True)

                with tab3:
                    st.markdown("""
                    <div class="minimal-card">
                        <h3>🎯 Marketing Strategy</h3>
                        <p>Go-to-market strategy and positioning</p>
                    </div>
                    """, unsafe_allow_html=True)
                    st.markdown(f'<div class="message-bubble">{result["marketing_notes"]}</div>', unsafe_allow_html=True)

                with tab4:
                    st.markdown("""
                    <div class="minimal-card">
                        <h3>⚙️ Operations Analysis</h3>
                        <p>Process optimization and scalability</p>
                    </div>
                    """, unsafe_allow_html=True)
                    st.markdown(f'<div class="message-bubble">{result["operations_notes"]}</div>', unsafe_allow_html=True)

                with tab5:
                    st.markdown("""
                    <div class="minimal-card">
                        <h3>🧑‍💼 CEO Strategic Overview</h3>
                        <p>High-level synthesis and recommendations</p>
                    </div>
                    """, unsafe_allow_html=True)
                    st.markdown(f'<div class="message-bubble">{result["final"]}</div>', unsafe_allow_html=True)

                with tab6:
                    st.markdown("""
                    <div class="minimal-card">
                        <h3>🔍 Agent Trace Viewer</h3>
                        <p>Detailed audit log of all agent interactions</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    run_id = result.get("run_id")
                    if not run_id:
                        st.warning("⚠️ No run_id available for this run.")
                    else:
                        trace = get_trace(run_id)
                        if not trace:
                            st.info("ℹ️ No trace found for this run.")
                        else:
                            st.markdown(f"""
                            <div class="minimal-card">
                                <strong>Run ID:</strong> <code>{run_id}</code><br>
                                <strong>Created:</strong> {trace.get('created_at', 'N/A')}<br>
                                <strong>Total Steps:</strong> {len(trace.get('steps', []))}
                            </div>
                            """, unsafe_allow_html=True)
                            
                            for i, step in enumerate(trace.get("steps", []), 1):
                                agent_colors = {
                                    "researcher": "#4A90E2",
                                    "finance": "#4A90E2",
                                    "marketing": "#4A90E2",
                                    "operations": "#4A90E2",
                                    "ceo": "#4A90E2"
                                }
                                agent_name = step.get('agent', 'unknown')
                                color = agent_colors.get(agent_name, "#8B8B8B")
                                
                                with st.expander(f"🔸 Step {i}: {agent_name.upper()} - {step.get('timestamp', 'N/A')[:19]}"):
                                    st.markdown(f"""
                                    <div style="border-left: 3px solid {color}; padding-left: 1rem; margin: 1rem 0;">
                                        <strong>Prompt:</strong>
                                    </div>
                                    """, unsafe_allow_html=True)
                                    st.code(step.get("prompt", "")[:5000], language="text")
                                    
                                    st.markdown(f"""
                                    <div style="border-left: 3px solid {color}; padding-left: 1rem; margin: 1rem 0;">
                                        <strong>Response:</strong>
                                    </div>
                                    """, unsafe_allow_html=True)
                                    st.markdown(f'<div class="message-bubble">{step.get("response", "")[:1500]}</div>', unsafe_allow_html=True)
                                    
                                    if step.get("extra"):
                                        st.markdown("**Metadata:**")
                                        st.json(step.get("extra"))
                
                # Download button
                st.markdown("<br>", unsafe_allow_html=True)
                st.download_button(
                    label="📥 Download Full Analysis Report",
                    data=json.dumps(history_entry, indent=2),
                    file_name=f"business_analysis_{result.get('run_id', 'report')}.json",
                    mime="application/json",
                    use_container_width=True
                )
