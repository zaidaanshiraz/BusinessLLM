# 🎯 Enterprise UI - Quick Start Guide

## 🚀 Launch the New UI

```bash
streamlit run src/app/app_enterprise.py
```

**Access at:** http://localhost:8501

---

## ✨ What You'll See

### **1. Professional Header**
- 🎯 Large logo icon
- Gradient purple background
- "Business AI Assistant" title
- "Enterprise Multi-Agent Intelligence Platform" subtitle
- 3 feature badges (5 AI Agents, 100% Private, Local AI)

### **2. Stats Dashboard**
- 4 metric cards in a row:
  - 🤖 **5** AI Agents
  - 📚 **800+** Documents
  - 💬 **X** Conversations
  - 🔒 **100%** Private

### **3. Welcome Message** (dismissible)
- Feature highlights
- Usage tips
- Pro tip callout

### **4. Sidebar Controls**
- 🌓 **Theme Toggle** (Light/Dark)
- 🎯 **Mode Selection** (General Chat / Multi-Agent)
- 🎭 **AI Persona** (5 options with descriptions)
- 📚 **PDF Upload** (collapsible)
- 💬 **Recent Conversations** (last 5)
- 📡 **System Status** (Online/Secure)

### **5. Main Content**
Depends on mode selected:

#### **General Chat Mode**
- Input method selector (Text/Voice)
- Text area with placeholder hints
- Professional chat bubbles
- Business term tooltips
- "Try Multi-Agent" suggestion box

#### **Multi-Agent Mode**
- 5 agent showcase cards (gradient backgrounds)
- Input method selector
- Advanced settings (collapsible)
- Progress tracking during analysis
- Run ID badge (copyable)
- Executive summary (green gradient box)
- 6 tabs:
  - 📘 Research Evidence
  - 💰 Financial Analysis (+ metrics)
  - 🎯 Marketing Strategy
  - ⚙️ Operations Plan (+ process flow)
  - 🧑‍💼 CEO Overview
  - 🔍 Agent Trace (accordion)

### **6. Footer**
- Version number
- Technology stack
- Your attribution + GitHub link
- Copyright notice

---

## 🎨 Theme Switching

**To switch themes:**
1. Go to sidebar
2. Click 🌓 Theme section
3. Select "Light Mode ☀️" or "Dark Mode 🌙"
4. Page auto-refreshes with new theme

**Light Mode:**
- White backgrounds
- Dark text
- Vibrant purple gradients
- Subtle shadows

**Dark Mode:**
- Dark charcoal backgrounds
- Light text
- Softer purple gradients
- Enhanced shadows

---

## 💡 Pro Tips

### **Get Best Results**
1. **Choose the right persona** - Strategy Consultant for frameworks, Investor for ROI focus
2. **Use Multi-Agent mode** for complex business decisions
3. **Provide detailed context** in your query (target market, pricing, competitors)
4. **Check the trace tab** to see how agents reached conclusions

### **Speed Up Analysis**
- Use General Chat for quick questions
- Enable caching (if available)
- Keep queries focused

### **Leverage Features**
- **Voice Upload**: Record your pitch and upload audio
- **PDF Upload**: Add your business books/reports to knowledge base
- **Download Reports**: Save analyses as JSON for records
- **Copy Run ID**: Track specific analyses later

---

## 📊 Business Visualizations

### **Finance Tab**
- Quick Insights metrics (ROI, Break-even, Risk)
- Styled financial analysis
- Business term tooltips (ROI, CAC, LTV, etc.)

### **Operations Tab**
- Process flow diagram (emoji-based)
- 📥 Input → ⚙️ Process → 🔍 QC → 📤 Output → 📊 Metrics

### **Trace Tab**
- Color-coded agent steps
- Collapsible accordion UI
- Full prompt/response visibility

---

## 🔧 Customization

### **Change Brand Colors**
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#667eea"  # Your brand color
```

### **Update Footer**
Edit `src/app/app_enterprise.py`:
```python
# Search for render_footer() and update:
<a href="https://github.com/YOUR_USERNAME/business-llm">
```

### **Modify Welcome Message**
Edit `src/app/ui_components.py`:
```python
def render_welcome_message(is_dark_mode=False):
    # Customize the content here
```

---

## 📝 Keyboard Shortcuts

- **Ctrl+Enter**: Submit form (when in text area)
- **Ctrl+K**: Focus search (Streamlit default)
- **Escape**: Close modals/dialogs

---

## 🐛 Known Limitations

1. **Voice Upload**: Requires Google Speech API (free tier limits apply)
2. **PDF Processing**: Large files may timeout (300s limit)
3. **Multi-Agent**: Can take 30-60 seconds for full analysis
4. **Theme**: Requires page refresh to apply

---

## 📞 Need Help?

1. **Check the logs**: Terminal output shows any errors
2. **Review trace**: Agent Trace tab shows execution details
3. **Restart app**: `Ctrl+C` in terminal, then rerun
4. **Check docs**: See `UI_ENTERPRISE_README.md` for full guide

---

## 🎯 Feature Comparison

| Feature | Original UI | Enterprise UI |
|---------|-------------|---------------|
| Theme | Light only | Light + Dark |
| Header | Simple | Branded logo |
| Stats | None | 4-card dashboard |
| Agents | Text tabs | Gradient cards |
| Loading | Default | Custom animation |
| Messages | Plain | Chat bubbles |
| Tooltips | None | Business terms |
| Progress | None | Step-by-step |
| Welcome | None | Onboarding |
| Footer | None | Professional |

---

## ✅ Quick Checklist

Before using the app:
- [ ] Ollama running (local LLM)
- [ ] ChromaDB populated (run ingestion scripts if needed)
- [ ] Python environment activated
- [ ] All dependencies installed
- [ ] Port 8501 available

First-time setup:
- [ ] Choose your preferred theme
- [ ] Select a persona
- [ ] Read welcome message
- [ ] Try general chat first
- [ ] Test multi-agent analysis
- [ ] Upload a PDF (optional)
- [ ] Check trace viewer

---

**🎉 Enjoy your enterprise-grade Business AI Assistant!**

*v2.0 Enterprise Edition - December 2025*
