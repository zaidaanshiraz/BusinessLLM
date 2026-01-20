import json
import requests
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

# -----------------------------------
# Load Chroma + BGE Embeddings
# -----------------------------------
embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en")

db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)


# -----------------------------------
# Format Prompt using RAG Context
# -----------------------------------
def build_prompt(query, docs):
    context_blocks = []
    for d in docs:
        source = d.metadata.get("source", "unknown")
        chunk_id = d.metadata.get("chunk", "N/A")
        block = f"[Source: {source} | Chunk {chunk_id}]\n{d.page_content}"
        context_blocks.append(block)

    context_text = "\n\n---\n\n".join(context_blocks)

    prompt = f"""
You are a highly knowledgeable Business & MBA expert.

Use ONLY the information from the context below.
If context is missing, clearly say: "Not enough information."

Answer in structured points so a student can understand easily.

##############################
CONTEXT:
{context_text}
##############################

QUESTION:
{query}

FINAL ANSWER:
"""

    return prompt


# -----------------------------------
# Ollama Generate (stream)
# -----------------------------------
def ollama_stream_generate(prompt, model="mistral"):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True
    }

    try:
        response = requests.post(url, json=payload, stream=True, timeout=120)
    except Exception as e:
        console.print(f"[bold red]❌ Could not connect to Ollama: {e}")
        return None

    full_output = ""

    for line in response.iter_lines():
        if not line:
            continue

        try:
            data = json.loads(line.decode("utf-8"))
        except:
            continue

        if "response" in data:
            piece = data["response"]
            full_output += piece
            print(piece, end="", flush=True)

        if data.get("done"):
            break

    print("\n")
    return full_output.strip()


# -----------------------------------
# Main Ask Function
# -----------------------------------
def ask_business_ai(query):
    console.print(Panel.fit(f"[bold green]🔍 Searching Knowledge Base...", border_style="green"))

    docs = db.similarity_search(query, k=5)

    if not docs:
        console.print("[red]❌ No relevant information found in the RAG database.")
        return "No context available."

    console.print(Panel.fit("[bold cyan]📘 Retrieved Relevant Chunks", border_style="cyan"))

    for d in docs:
        txt = d.page_content[:200].replace("\n", " ")
        source = d.metadata.get("source", "unknown")
        console.print(f"[yellow]- From {source}[/yellow]: {txt}...")

    prompt = build_prompt(query, docs)

    console.print(Panel.fit("[bold magenta]🤖 Querying Mistral 7B via Ollama...", border_style="magenta"))
    answer = ollama_stream_generate(prompt)

    if answer:
        console.print(Panel(answer, title="[bold green]Final Answer[/bold green]", border_style="green"))

    return answer


# -----------------------------------
# Test
# -----------------------------------
if __name__ == "__main__":
    console.print(Panel.fit("[bold white on blue]Business LLM Query Test[/bold white on blue]"))
    
    question = "Explain the marketing mix"
    print(f"\nQuestion: {question}\n")

    ask_business_ai(question)
