# ==========================================================
# FILE: pdf_to_text_and_json.py
# PURPOSE: Convert a PDF into a structured JSON corpus
# ==========================================================

from PyPDF2 import PdfReader
import json, os

def convert_pdf_to_json(pdf_path, output_dir):
    reader = PdfReader(pdf_path)
    chunks = []
    chunk_size = 1000  # characters per chunk

    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        for j in range(0, len(text), chunk_size):
            chunk_text = text[j:j + chunk_size]
            chunks.append({
                "id": f"page{i+1}_chunk{j//chunk_size+1}",
                "page": i + 1,
                "text": chunk_text.strip()
            })

    out_name = os.path.splitext(os.path.basename(pdf_path))[0] + "_chunks.json"
    out_path = os.path.join(output_dir, out_name)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    # Optional .txt for readability
    txt_path = out_path.replace("_chunks.json", ".txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(f"[Page {c['page']}]\n{c['text']}\n\n")

    print(f"✅ Saved: {out_path} and {txt_path}")
    return out_path

if __name__ == "__main__":
    convert_pdf_to_json(r"C:\mini-RAG\incoming\Chapter1.pdf", r"C:\mini-RAG\corpora")
