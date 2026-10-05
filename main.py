import os
import json
import time
import hashlib
import pandas as pd
import torch
import chromadb
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from sentence_transformers import SentenceTransformer
from transformers import pipeline

# --- CONFIG ---
EXCEL_FOLDER = r"/content/rag_data/Excel_main"
CHROMA_DB_PATH = "./chroma_db"
META_FILE = "sync_meta.json"
BATCH_SIZE = 512  # Tune based on GPU VRAM
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# --- INIT DATABASE ---
chroma_client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
collection = chroma_client.get_or_create_collection("excel_summaries")

# --- META HANDLING ---
def load_meta():
    return json.load(open(META_FILE)) if os.path.exists(META_FILE) else {}

def save_meta(meta):
    json.dump(meta, open(META_FILE, "w"), indent=2)

meta = load_meta()

# --- LOAD MODELS ---
print(f"🔹 Loading models on {DEVICE.upper()} ...")
embedding_model = SentenceTransformer("intfloat/e5-base-v2", device=DEVICE)
summarizer = pipeline(
    "summarization",
    model="facebook/bart-base",
    device=0 if DEVICE == "cuda" else -1
)
print("✅ Models ready.\n")

# --- FAST HASH FUNCTION ---
def row_hash(row):
    return hashlib.md5(str(tuple(row)).encode()).hexdigest()

# --- PROCESS FUNCTION ---
def process_csv_gpu(file_path, file_meta):
    file_name = os.path.basename(file_path)
    new_meta = {}
    print(f"[START] {file_name}")

    chunks = pd.read_csv(file_path, chunksize=BATCH_SIZE)
    for chunk_idx, chunk in enumerate(chunks):
        chunk.columns = [c.strip() for c in chunk.columns]
        chunk = chunk.dropna()
        chunk = chunk[chunk.apply(lambda x: all(str(v).strip() != "" for v in x), axis=1)]

        prompts, ids, metas = [], [], []
        for _, row in chunk.iterrows():
            rid = str(row["Employee_ID"])
            hash_val = row_hash(row)
            if rid in file_meta and file_meta[rid] == hash_val:
                continue
            file_meta[rid] = hash_val
            prompt = (
                f"Summarize briefly: Employee {row['Employee_ID']} "
                f"worked on {row['Project_Work']} with accuracy {row['Accuracy(%)']}%. "
                f"Feedback: {row['Feedback']}."
            )
            prompts.append(prompt)
            ids.append(f"{file_name}-{rid}")
            metas.append({"file": file_name})

        if prompts:
            summaries = summarizer(
                prompts,
                batch_size=min(16, len(prompts)),
                truncation=True,
                max_length=40,
                min_length=5
            )
            texts = [s["summary_text"] for s in summaries]
            embeddings = embedding_model.encode(texts, batch_size=64, convert_to_numpy=True).tolist()

            collection.upsert(
                ids=ids,
                documents=texts,
                embeddings=embeddings,
                metadatas=metas
            )

            print(f"[SYNC] Chunk {chunk_idx+1}: {len(texts)} rows processed on GPU")

    print(f"[DONE] {file_name}")
    return file_meta

# --- WATCHDOG HANDLER ---
class CSVHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.src_path.endswith(".csv"):
            fname = os.path.basename(event.src_path)
            print(f"[WATCHDOG] File changed: {fname}")
            file_meta = meta.get(fname, {})
            new_meta = process_csv_gpu(event.src_path, file_meta)
            meta[fname] = new_meta
            save_meta(meta)

# --- MAIN ---
if __name__ == "__main__":
    start = time.time()
    for fname in os.listdir(EXCEL_FOLDER):
        if fname.endswith(".csv"):
            path = os.path.join(EXCEL_FOLDER, fname)
            file_meta = meta.get(fname, {})
            new_meta = process_csv_gpu(path, file_meta)
            meta[fname] = new_meta
    save_meta(meta)
    print(f"⏱ Initial sync completed in {time.time() - start:.2f}s")

    observer = Observer()
    observer.schedule(CSVHandler(), path=EXCEL_FOLDER, recursive=False)
    observer.start()
    print(f"🚀 GPU RAG Sync Service running on {DEVICE.upper()}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("🛑 Stopping service...")
    observer.join()