# ==========================================================
# FILE: watcher.py
# PURPOSE: Auto-convert new PDFs in /incoming to JSON in /corpora
# ==========================================================
import time, os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pdf_to_text_and_json import convert_pdf_to_json

BASE = r"C:\mini-RAG"
INCOMING = os.path.join(BASE, "incoming")
CORPORA = os.path.join(BASE, "corpora")
os.makedirs(INCOMING, exist_ok=True)
os.makedirs(CORPORA, exist_ok=True)

class PDFHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.src_path.lower().endswith(".pdf"):
            time.sleep(1)  # ensure write completes
            print(f"📘 Detected: {os.path.basename(event.src_path)}")
            convert_pdf_to_json(event.src_path, CORPORA)

if __name__ == "__main__":
    print("👀 Watching for PDFs in:", INCOMING)
    observer = Observer()
    observer.schedule(PDFHandler(), INCOMING, recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
