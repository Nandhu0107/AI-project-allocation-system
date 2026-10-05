# AI-Driven Intelligent Project Allocation System using NLP

An MCA mini-project by Nandhagopal R exploring retrieval-augmented generation for matching employees to project requirements.

## Included prototype
The supplied notebook implements the data ingestion and retrieval foundation: it reads employee project records from CSV files, generates text summaries with a Transformers pipeline, encodes them with Sentence Transformers, and stores embeddings in a persistent ChromaDB collection. A Watchdog handler monitors CSV changes and synchronizes updated records using row hashes. The notebook also includes an example semantic search.

The presentation describes the wider project allocation design. A complete allocation application or user interface is not included in these source files.

## Files
- nandhu_project.ipynb: original Colab notebook, with outputs cleared.
- main.py: synchronization service extracted from the notebook's writefile cell.
- Project_Allocation_Presentation.pptx: original project presentation from Drive.

## Tools
Python, pandas, PyTorch, Transformers, Sentence Transformers, ChromaDB and Watchdog.

## Opening the work
Install requirements.txt and open the notebook in Jupyter or Colab. main.py expects CSV data in EXCEL_FOLDER, currently /content/rag_data/Excel_main. Configure this path and provide appropriate data before running it. Model downloads may require Internet access and substantial memory.

Employee records and generated databases are not bundled. The source is an exploratory prototype and has not been rerun during publishing. Notebook setup and cleanup cells should be reviewed before use.
