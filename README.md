# AI-Driven Project Allocation System

A Python-based NLP and Retrieval-Augmented Generation (RAG) project that organizes employee project records and retrieves relevant profiles for project requirements using semantic similarity.

## Overview

The project explores how structured employee information can be transformed into searchable knowledge. It ingests CSV records, creates concise summaries, generates embeddings, stores them in ChromaDB, and retrieves relevant records from natural-language project queries.

## Features

- CSV ingestion and basic record validation
- Row-level hashing to identify changed employee records
- Transformer-based text summarization
- Sentence-transformer embeddings
- Persistent ChromaDB vector storage
- Semantic retrieval for project requirements
- File monitoring with Watchdog for incremental updates
- CUDA acceleration when available, with CPU fallback

## Architecture

```text
Employee CSV files
      |
      v
Read and validate records
      |
      v
Detect changed rows (hashes)
      |
      v
Summarize employee experience
      |
      v
Generate text embeddings
      |
      v
ChromaDB persistent collection
      |
      v
Semantic search <--- Project requirement query
      |
      v
Relevant employee records
```

## Technology Stack

| Area | Tools |
|---|---|
| Language | Python |
| Data processing | pandas |
| NLP | Hugging Face Transformers |
| Summarization | `facebook/bart-base` |
| Embeddings | `intfloat/e5-base-v2` |
| Vector database | ChromaDB |
| Acceleration | PyTorch, CUDA when available |
| File monitoring | Watchdog |

## Repository Structure

```text
AI-project-allocation-system/
├── main.py
├── nandhu_project.ipynb
├── requirements.txt
├── Project_Allocation_Presentation.pptx
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Nandhu0107/AI-project-allocation-system.git
cd AI-project-allocation-system
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\\Scripts\\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare input data

Place CSV files in the folder configured by `EXCEL_FOLDER` in `main.py`. The current code expects employee fields including `Employee_ID`, `Project_Work`, `Accuracy(%)`, and `Feedback`. Update the configured path and ensure the CSV headers match the fields accessed by the script.

### 5. Run the ingestion and sync service

```bash
python main.py
```

The first run builds or updates the persistent ChromaDB collection. The process then watches the configured folder for modified CSV files. Semantic-search examples are available in the notebook.

## Evaluation and Limitations

This repository demonstrates the ingestion, embedding, storage, and retrieval workflow. A labelled benchmark of correct employee-to-project matches and formal retrieval metrics such as Precision@K, Recall@K, MRR, and nDCG have not yet been established. No retrieval-accuracy claim is made here.

The project is a prototype. Input validation, configurable paths, automated tests, access control, and a production user interface are useful next steps.

## Future Improvements

- Add a labelled evaluation dataset and retrieval benchmarks
- Combine keyword and semantic retrieval
- Add explainable ranking factors for recommendations
- Provide a web interface for project managers
- Add tests, structured logging, and configuration through environment variables

## Author

**Nandhagopal Rajasekaran**  
MCA Graduate | Aspiring AI Developer

- GitHub: [@Nandhu0107](https://github.com/Nandhu0107)

---

*Built as an academic project exploring NLP, semantic search, and RAG-based information retrieval.*