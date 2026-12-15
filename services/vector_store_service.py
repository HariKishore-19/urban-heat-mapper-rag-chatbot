import sqlite3
from pathlib import Path

import numpy as np
from usearch.index import Index

from core.paths import INDEX_PATH, SQLITE_PATH, VECTOR_DB_DIR


def save_chunks_and_vectors(chunks, vectors) -> None:
    """Persist vectors in USearch and chunk text/page metadata in SQLite."""
    if len(chunks) != len(vectors):
        raise ValueError("The number of chunks and vectors must be equal.")
    if not chunks:
        raise ValueError("There are no chunks to save.")

    VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)

    matrix = np.asarray(vectors, dtype=np.float32)
    if matrix.ndim != 2:
        raise ValueError("Embedding output must be a two-dimensional matrix.")

    # A fresh index prevents old chunks from being mixed with a new PDF version.
    index = Index(ndim=matrix.shape[1], metric="cos", dtype="f32")
    keys = np.arange(len(chunks), dtype=np.uint64)
    index.add(keys, matrix)
    index.save(str(INDEX_PATH))

    with sqlite3.connect(SQLITE_PATH) as connection:
        connection.execute("DROP TABLE IF EXISTS chunks")
        connection.execute(
            """
            CREATE TABLE chunks (
                id INTEGER PRIMARY KEY,
                content TEXT NOT NULL,
                page INTEGER
            )
            """
        )
        rows = []
        for chunk_id, chunk in enumerate(chunks):
            page = chunk.metadata.get("page")
            rows.append((chunk_id, chunk.page_content, page))
        connection.executemany(
            "INSERT INTO chunks (id, content, page) VALUES (?, ?, ?)",
            rows,
        )
        connection.commit()


def load_index():
    """Load the saved USearch index, or explain how to create it."""
    if not INDEX_PATH.exists() or not SQLITE_PATH.exists():
        raise FileNotFoundError(
            "The vector database has not been created. Run: python ingest.py"
        )

    # USearch restores index dimensions and metric from the saved index.
    return Index.restore(str(INDEX_PATH))


def get_chunks_by_ids(ids):
    """Read the text and page numbers for the retrieved vector IDs."""
    if not ids:
        return []

    placeholders = ",".join("?" for _ in ids)
    with sqlite3.connect(SQLITE_PATH) as connection:
        rows = connection.execute(
            f"SELECT id, content, page FROM chunks WHERE id IN ({placeholders})",
            [int(item) for item in ids],
        ).fetchall()

    row_map = {row[0]: row for row in rows}
    return [row_map[int(item)] for item in ids if int(item) in row_map]
