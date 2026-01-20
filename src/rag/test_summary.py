# src/rag/test_summary.py

import sys
import os

# Add root directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from src.rag.summarizer import EvidenceSummarizer

def test_summary(query):
    # Load embeddings and database
    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en")
    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )
    
    # Retrieve documents
    docs = db.similarity_search(query, k=5)

    print("\nTop retrieved documents =", len(docs))

    summarizer = EvidenceSummarizer()
    summary = summarizer.summarize(docs)

    print("\n================ SUMMARY ================")
    print(summary)

if __name__ == "__main__":
    test_summary("Explain pricing strategies for SaaS products")
