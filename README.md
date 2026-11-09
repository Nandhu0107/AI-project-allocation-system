<h1 align="center">AI-Driven Intelligent Project Allocation System using NLP</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Hugging%20Face-Transformers-FFD21E?logo=huggingface&logoColor=black" alt="Transformers">
  <img src="https://img.shields.io/badge/Vector%20DB-ChromaDB-FF6446" alt="ChromaDB">
  <img src="https://img.shields.io/badge/Architecture-RAG-6A1B9A" alt="RAG">
  <img src="https://img.shields.io/badge/PyTorch-GPU%20%7C%20CPU-EE4C2C?logo=pytorch&logoColor=white" alt="PyTorch">
</p>

<p align="center">
  An MCA mini-project that uses <b>Retrieval-Augmented Generation (RAG)</b> to match employees to projects based on skills, experience and project requirements.
</p>

---

## Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Models Used](#models-used)
- [Evaluation](#evaluation)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Current Status and Roadmap](#current-status-and-roadmap)
- [Author](#author)

---

## Overview

Assigning the right employees to the right projects is critical for project success, productivity and employee satisfaction. This system builds a continuously updated **knowledge base of employee records** and uses **semantic search** to find the best-fit employees for a given project, based on what a record means rather than exact keyword matches.

## Problem Statement

Approaches based on fine-tuning a language model have clear limits:

| Limitation | Impact |
| --- | --- |
| Needs frequent retraining | Every new skill or project change requires another training run |
| Poor generalisation | Struggles with new queries that differ from the training data |
| High maintenance cost | Ongoing data preparation, retraining and infrastructure work |
| Fixed knowledge | Cannot use real-time employee or project information |

**Solution:** a RAG approach that keeps knowledge in a vector database updated in real time, so new information is available immediately without retraining.

## Key Features

- **Semantic search**: finds employees by meaning, not just keywords
- **Incremental sync**: only new or changed records are processed, using row-level fingerprints (hashes)
- **Live monitoring**: Watchdog detects CSV changes automatically
- **Automatic summaries**: each employee record is condensed with a Transformer model
- **Persistent storage**: ChromaDB saves embeddings to disk between runs
- **GPU support**: uses CUDA when available, otherwise the CPU

## System Architecture

```
┌──────────────┐    ┌──────────────────┐    ┌──────────────────┐    ┌──────────────┐
│  Employee    │───►│   Summariser     │───►│   Embeddings     │───►│   ChromaDB   │
│  CSV files   │    │  (BART-base)     │    │  (E5-base-v2)    │    │ Vector Store │
└──────┬───────┘    └──────────────────┘    └──────────────────┘    └──────┬───────┘
       │                                                                   │
       │  Watchdog detects changes                                         ▼
       └───────────────────────── (row hashes) ◄───────────┐      ┌────────────────┐
                                                           │      │ Semantic Search│
                                                    sync_meta.json│ (project query)│
                                                                  └───────┬────────┘
                                                                          ▼
                                                                  Best-fit employees
```

**Pipeline**

| Step | Component | Description |
| --- | --- | --- |
| 1 | Data ingestion | Reads employee project records from CSV files |
| 2 | Change detection | Hashes each row and compares with `sync_meta.json` to skip unchanged records |
| 3 | Summarisation | Condenses each record into a short summary |
| 4 | Embedding | Converts summaries into dense vectors |
| 5 | Storage | Saves vectors and record details in the `excel_summaries` ChromaDB collection |
| 6 | Retrieval | Turns a project requirement into a vector and returns the closest employee records |

## Models Used

| Task | Model | Source |
| --- | --- | --- |
| Summarisation | `facebook/bart-base` | Hugging Face Transformers |
| Text embeddings | `intfloat/e5-base-v2` | Sentence Transformers |
| Vector search | ChromaDB (persistent client) | Chroma |

## Evaluation

This repository contains the **retrieval foundation** of the system. Retrieval quality has not yet been measured against a labelled set of correct employee–project matches, so no accuracy figures are reported.

The planned evaluation uses standard retrieval metrics:

| Metric | What it measures |
| --- | --- |
| Precision@K | Share of the top K suggested employees who are a good match |
| Recall@K | Share of all suitable employees that appear in the top K |
| MRR (Mean Reciprocal Rank) | How high the first correct match appears in the results |
| nDCG@K | Quality of the ranking, giving more weight to correct matches near the top |
| Sync latency | Time from a CSV change to the updated record being searchable |
| Ingestion throughput | Records summarised and embedded per second (GPU vs CPU) |

Currently the system can be checked with `test.py` in the notebook, which reports the total number of records stored in ChromaDB, and with sample semantic search queries.

## Project Structure

```
ai-project-allocation-system/
├── nandhu_project.ipynb                  # Colab notebook: setup, data loading, sync service, search tests
├── main.py                               # Sync service: summarise → embed → store, with live monitoring
├── requirements.txt                      # Python dependencies
└── Project_Allocation_Presentation.pptx  # Project presentation (objectives, scope, design)
```

## Installation

```bash
git clone https://github.com/Nandhu0107/ai-project-allocation-system.git
cd ai-project-allocation-system
pip install -r requirements.txt
```

**Dependencies:** pandas, PyTorch, Transformers, Sentence Transformers, ChromaDB, Watchdog.

## Usage

1. Place employee CSV files in a folder.
2. Set `EXCEL_FOLDER` in `main.py` to that folder (default: `/content/rag_data/Excel_main`, the Colab path).
3. Start the sync service:

   ```bash
   python main.py
   ```

4. The service builds `./chroma_db` and keeps watching the folder. Edit or add a CSV and only the changed rows are processed again.
5. Run semantic search queries from the notebook to find matching employees.

> **Note:** the first run downloads the models from Hugging Face, which needs internet access and enough memory (a GPU is recommended).

## Current Status and Roadmap

| Component | Status |
| --- | --- |
| CSV ingestion and change detection | Done |
| Summarisation and embedding pipeline | Done |
| ChromaDB vector storage | Done |
| Semantic search | Done |
| Hybrid search (keyword + semantic) | Planned |
| LLM reasoning (LLaMA) for explained recommendations | Planned |
| Retrieval evaluation (Precision@K, MRR, nDCG) | Planned |
| Web interface for HR and project managers | Planned |

> Employee data and the generated database are not included in this repository.

## Author

**Nandhagopal R**, Master of Computer Applications (MCA)

Guide: **Dr. Mohamed Divan Masood**
