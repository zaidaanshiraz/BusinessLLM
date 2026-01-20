# src/agents/researcher_agent.py

import sys
import os

# add root path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from src.rag.summarizer import EvidenceSummarizer


class ResearcherAgent:
    def __init__(self, k=6):
        # Load embeddings and database
        embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en")
        self.db = Chroma(
            persist_directory="chroma_db",
            embedding_function=embeddings
        )
        self.summarizer = EvidenceSummarizer()
        self.k = k

    def run(self, query, run_id=None, persona="Business Assistant"):
        """
        Main pipeline:
        1) Retrieve top-k chunks
        2) Summarize them into clean evidence
        3) Return raw docs + summary
        """

        # Step 1: Retrieve
        docs = self.db.similarity_search(query, k=self.k)

        if not docs:
            return {
                "docs": [],
                "summary": "No evidence found in the RAG database.",
            }

        # Step 2: Summarize with our new summarizer
        summary = self.summarizer.summarize(docs, run_id=run_id, persona=persona)

        return {
            "docs": docs,
            "summary": summary
        }
