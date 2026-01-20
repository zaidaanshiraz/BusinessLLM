Business LLM - Enterprise Business Intelligence Assistant
========================================================

Professional, enterprise-grade Business LLM system that combines Retrieval-Augmented Generation (RAG) with a multi-agent analysis pipeline. The project provides a Streamlit UI for interactive use and a FastAPI backend for programmatic access. It supports general chat for quick answers and a multi-agent workflow for deeper, structured business analysis.

Table of Contents
-----------------
- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [How to Run the App (Streamlit)](#how-to-run-the-app-streamlit)
- [How to Run the API (FastAPI)](#how-to-run-the-api-fastapi)
- [Document Ingestion and RAG](#document-ingestion-and-rag)
- [Multi-Agent Analysis Flow](#multi-agent-analysis-flow)
- [Tracing and Logs](#tracing-and-logs)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [Security and Privacy](#security-and-privacy)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)

Overview
--------
This project delivers structured, high-quality business analysis by combining a local knowledge base with a multi-agent reasoning system. It is designed for enterprise usage with transparency, traceability, and modularity. The system runs locally, stores logs locally, and keeps data under your control.

Key Features
------------
- Dual modes: General Chat and Multi-Agent Business Analysis
- Local RAG pipeline over uploaded documents (PDF to text to vector DB)
- Five specialized agents: Research, Finance, Marketing, Operations, CEO
- End-to-end tracing for auditability of agent reasoning
- Streamlit UI with enterprise-ready components
- FastAPI backend for integration with other systems
- Local storage of chat history and run artifacts

Architecture
------------
1) Ingestion: PDF documents are converted to text and stored locally.
2) RAG: Text is embedded and indexed in a local Chroma vector database.
3) Orchestration: A multi-agent pipeline is coordinated by an orchestrator.
4) Agents: Each agent analyzes the query using evidence and its role.
5) Synthesis: The CEO agent consolidates final recommendations.
6) UI/API: Streamlit UI and FastAPI endpoints expose the system.

Tech Stack
----------
- Python 3.10+
- Streamlit (UI)
- FastAPI (API)
- LangChain (LLM orchestration)
- ChromaDB (vector storage)
- HuggingFace Embeddings (text embeddings)
- Tesseract + Poppler (optional OCR/PDF processing)

Getting Started
--------------
1) Create and activate a virtual environment.
2) Install dependencies from requirements.txt.
3) Run the Streamlit UI or the API server.

How to Run the App (Streamlit)
------------------------------
The Streamlit app entry point is:

    src/app/app.py

Run it with:

    streamlit run src/app/app.py

How to Run the API (FastAPI)
----------------------------
The FastAPI server is located at:

    src/api/server.py

Run it with:

    uvicorn src.api.server:app --host 0.0.0.0 --port 8000

Document Ingestion and RAG
--------------------------
1) Upload PDFs in the Streamlit sidebar.
2) The ingestion pipeline runs:
   - src/ingestion/pdf_to_text.py
   - src/ingestion/build_rag.py
3) Chroma DB is rebuilt in the local chroma_db directory.

Multi-Agent Analysis Flow
-------------------------
- Research Agent: retrieves evidence using RAG
- Finance Agent: financial modeling and projections
- Marketing Agent: positioning and go-to-market
- Operations Agent: execution and scalability
- CEO Agent: final synthesis and recommendation

Tracing and Logs
----------------
Tracing is enabled for auditability. Each run generates a run_id and is stored in logs:

- logs/run_*.json
- logs/traces/<run_id>.json

The Streamlit UI exposes a trace viewer tab to inspect each agent step.

Configuration
-------------
- Streamlit theme: .streamlit/config.toml
- Chat history: logs/chat_history.json
- Local data paths: data/, chroma_db/, embeddings/

Project Structure
-----------------
- src/
  - app/                 Streamlit UI
  - api/                 FastAPI server
  - ingestion/           PDF to text and RAG builder
  - rag/                 RAG helpers and models
  - agents/              Specialized business agents
  - utils/               Tracing and shared utilities
- data/                  Source documents and text
- chroma_db/             Vector database
- logs/                  Chat history and run artifacts

Security and Privacy
--------------------
- All data and logs remain local by default.
- The system is designed for offline or private deployments.
- Sensitive data should not be committed to version control.

Troubleshooting
---------------
- If the UI is not loading, verify the correct entry point: src/app/app.py
- If ingestion fails, confirm PDF tools are available (Poppler, Tesseract).
- If embeddings are missing, re-run the RAG build process.

Roadmap
-------
- Multi-user session support
- Advanced citation display
- Enhanced trace search and filtering
- Deployment scripts for containerized environments
