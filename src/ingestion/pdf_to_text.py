import os
import sys
import pytesseract
from pdf2image import convert_from_path
from langchain_community.document_loaders import PyPDFLoader

RAW_PDF_DIR = "data/raw_pdfs"
TEXT_OUTPUT_DIR = "data/text"

# Change this path to wherever Tesseract installed
pytesseract.pytesseract.tesseract_cmd = r"E:\Python Projects\Business LLM\Tesseract-OCR\tesseract.exe"

os.makedirs(TEXT_OUTPUT_DIR, exist_ok=True)

def extract_text_normal(pdf_path):
    """Try normal text extraction first"""
    try:
        loader = PyPDFLoader(pdf_path)
        pages = loader.load()
        return "\n".join([p.page_content for p in pages])
    except:
        return None

def extract_text_ocr(pdf_path):
    """OCR fallback method"""
    try:
        images = convert_from_path(pdf_path)
        full_text = ""

        for img in images:
            text = pytesseract.image_to_string(img, lang="eng")
            full_text += text + "\n"

        return full_text
    except Exception as e:
        print(f"[OCR ERROR] Could not OCR {pdf_path}: {e}")
        return None

def extract_text_from_pdfs():
    pdf_files = [f for f in os.listdir(RAW_PDF_DIR) if f.endswith(".pdf")]

    for pdf in pdf_files:
        pdf_path = os.path.join(RAW_PDF_DIR, pdf)
        print(f"[INFO] Processing: {pdf}")

        # Step 1: Try normal extraction
        text = extract_text_normal(pdf_path)

        if text and len(text.strip()) > 50:
            print(f"[✔] Extracted normally: {pdf}")

        else:
            print(f"[!] Normal extraction failed, switching to OCR: {pdf}")
            text = extract_text_ocr(pdf_path)

        if text:
            output_path = os.path.join(TEXT_OUTPUT_DIR, pdf.replace(".pdf", ".txt"))
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"[✔] Saved text: {pdf}\n")
        else:
            print(f"[❌] Completely failed: {pdf}\n")

if __name__ == "__main__":
    try:
        extract_text_from_pdfs()
        print("\n[✔] PDF to text extraction completed successfully")
        sys.exit(0)
    except Exception as e:
        print(f"\n[❌] Error during PDF extraction: {e}")
        sys.exit(1)
