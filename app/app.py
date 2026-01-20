# src/app/app.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from src.multi_agent_orchestrator import orchestrate


st.set_page_config(
    page_title="Business Multi-Agent LLM",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Business Multi-Agent AI System")
st.markdown("Ask MBA-level business questions and get multi-agent strategic answers.")

st.markdown("---")

# Input box
query = st.text_area(
    "💬 Enter your business question:",
    placeholder="e.g., How should we price a SaaS product for small businesses?",
    height=120
)

# Finance assumptions
with st.expander("⚙️ Optional: Finance Assumptions"):
    cost = st.text_input("Cost per user per month", value="5")
    margin = st.text_input("Target margin %", value="25%")

run_btn = st.button("🚀 Run Multi-Agent Analysis")

if run_btn:
    if not query.strip():
        st.error("Please enter a question.")
        st.stop()

    st.info("Running multi-agent pipeline... please wait.")

    finance_assumptions = {
        "cost_per_user_month": cost,
        "target_margin_pct": margin
    }

    result = orchestrate(query, finance_assumptions, use_cache=False)

    # Display results
    st.markdown("## 🧠 Final CEO Recommendation")
    st.success(result["final"])

    st.markdown("---")

    # Tabs for all agents
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["📘 Evidence (Research)", "💰 Finance", "🎯 Marketing", "⚙️ Operations", "🧑‍💼 CEO Output"]
    )

    with tab1:
        st.markdown("### 📘 Evidence Summary (Research Agent)")
        st.write(result["evidence_summary"])

    with tab2:
        st.markdown("### 💰 Finance Analysis")
        st.write(result["finance_notes"])

    with tab3:
        st.markdown("### 🎯 Marketing Strategy")
        st.write(result["marketing_notes"])

    with tab4:
        st.markdown("### ⚙️ Operations Analysis")
        st.write(result["operations_notes"])

    with tab5:
        st.markdown("### 🧑‍💼 CEO Final Output")
        st.write(result["final"])

    # Save log button
    st.download_button(
        label="📥 Download full analysis as JSON",
        data=str(result),
        file_name="business_ai_analysis.json"
    )

