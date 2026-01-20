# src/rag/retriever_inspect.py

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def inspect_retriever(query, k=5):
    console.print(Panel(f"[bold cyan]🔍 Retriever Inspection for Query[/bold cyan]\n{query}"))

    # Load embeddings (must match your DB)
    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en")

    # Load DB
    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    docs = db.similarity_search(query, k=k)

    if not docs:
        console.print("[bold red]❌ No chunks retrieved. Check your DB.[/bold red]")
        return

    # Build table
    table = Table(title=f"Top {k} Retrieved Chunks")
    table.add_column("Rank", style="yellow", width=5)
    table.add_column("Source File", style="cyan", width=30)
    table.add_column("Chunk ID", style="magenta", width=10)
    table.add_column("Preview (first 300 chars)", style="white")

    for i, d in enumerate(docs):
        source = d.metadata.get("source", "unknown")
        chunk_id = str(d.metadata.get("chunk", "N/A"))
        preview = d.page_content[:300].replace("\n", " ")

        table.add_row(str(i + 1), source, chunk_id, preview)

    console.print(table)


if __name__ == "__main__":
    # Example diagnostic question
    inspect_retriever("Explain pricing strategies for SaaS products", k=5)
