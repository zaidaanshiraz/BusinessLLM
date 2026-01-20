import os
import sys
import shutil
from pathlib import Path
from tqdm import tqdm

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

TEXT_DIR = Path("data/text")
DB_DIR = "chroma_db"

# --------------------
# CONFIG
# --------------------
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
BATCH_SIZE = 3000
EMBED_MODEL = "BAAI/bge-small-en"   # BEST embeddings for RAG
# --------------------


def clean_old_db():
    """Remove old DB for clean rebuild"""
    if os.path.exists(DB_DIR):
        shutil.rmtree(DB_DIR)
        print("[INFO] Old Chroma DB removed.")


def load_text_file(path):
    """Safe text loading"""
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except:
        print(f"[ERROR] Failed to read: {path.name}")
        return ""


def build_vector_db():
    print(f"[INFO] Starting RAG build from: {TEXT_DIR}")

    clean_old_db()

    # Load embedding model
    print("[INFO] Loading embeddings...")
    emb = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    # Setup Chroma
    db = Chroma(
        embedding_function=emb,
        persist_directory=DB_DIR
    )

    # Chunker
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    # Collect chunks with metadata
    all_chunks = []
    all_meta = []

    text_files = list(TEXT_DIR.glob("*.txt"))
    print(f"[INFO] Found {len(text_files)} text files.")

    for txt_file in tqdm(text_files, desc="Chunking files"):
        raw_text = load_text_file(txt_file)
        if not raw_text.strip():
            continue

        chunks = splitter.split_text(raw_text)

        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_meta.append({
                "source": txt_file.name,
                "chunk": i
            })

    print(f"[INFO] Total chunks created: {len(all_chunks)}")

    # Batch insert to Chroma
    print("[INFO] Adding chunks to Chroma...")

    for i in tqdm(range(0, len(all_chunks), BATCH_SIZE), desc="Embedding batches"):
        batch_texts = all_chunks[i : i + BATCH_SIZE]
        batch_meta = all_meta[i : i + BATCH_SIZE]

        db.add_texts(texts=batch_texts, metadatas=batch_meta)

    db.persist()
    print(f"[✔] RAG Database created successfully at '{DB_DIR}'")


if __name__ == "__main__":
    try:
        build_vector_db()
        print("\n[✔] RAG build completed successfully")
        sys.exit(0)
    except Exception as e:
        print(f"\n[❌] Error during RAG build: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
