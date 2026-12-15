# Urban Heat Mapper – Document-Based Conversational Chatbot

A modular Streamlit RAG application that answers questions using only the
Urban Heat Mapper project proposal PDF.

## 1. Project structure

- `app.py`: Streamlit application entry point.
- `ingest.py`: runs PDF ingestion.
- `core/`: configuration and project paths.
- `services/`: PDF loading, embeddings, vector storage, retrieval and answering.
- `prompts/`: question-rewriting and strict answer prompts.
- `ui/`: Streamlit chat interface.
- `data/`: place the proposal PDF here.
- `usearch_db/`: generated vector index and SQLite text metadata.

## 2. Setup (Windows CMD)

Activate the virtual environment you already created:

```bat
venv\Scripts\activate.bat
```

Install only the packages listed in this project's requirements file:

```bat
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then add your OpenAI API key to `.env`.
Do not share or commit the `.env` file.

Place the PDF at:

```text
data\urban_heat_mapper_proposal.pdf
```

## 3. Build the searchable PDF index

```bat
python ingest.py
```

This extracts PDF text, splits it into chunks, creates embeddings, stores vectors
in USearch and stores chunk text/page metadata in SQLite.

Run ingestion again whenever the proposal PDF changes.

## 4. Start the chatbot

```bat
streamlit run app.py
```

## 5. Important strict-answer behaviour

The app checks retrieval relevance before asking the language model to answer.
The answer prompt also instructs the model to use only retrieved proposal text.
If no sufficiently relevant chunk is found, the app returns:

> The information is not available in the provided Urban Heat Mapper project proposal.

The retrieval threshold is a configurable heuristic, not a formal guarantee.
Test it with questions that are answered in the PDF and questions that are
unrelated or absent from the PDF. Adjust `MIN_RELEVANCE_SCORE` in `.env` based
on those tests. The model can still make mistakes, so verify important answers
against the cited PDF pages.

## 6. Troubleshooting

- `OPENAI_API_KEY is missing`: add the key to `.env`.
- `Proposal PDF not found`: check the exact PDF filename and `data` folder.
- `vector database has not been created`: run `python ingest.py`.
- If dependencies fail to install, share the complete terminal error rather
  than installing random packages individually.
