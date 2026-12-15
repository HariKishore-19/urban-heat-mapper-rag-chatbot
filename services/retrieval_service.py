
import numpy as np

from core.config import MIN_RELEVANCE_SCORE, RETRIEVAL_TOP_K
from services.vector_store_service import (
    get_chunks_by_ids,
    load_index,
)


def retrieve_relevant_chunks(question: str, embedding_model):

    index = load_index()

    # Generate question embedding
    question_vector = embedding_model.embed_query(question)

    # Convert to NumPy float32 array
    question_vector = np.asarray(
        question_vector,
        dtype=np.float32
    )

    # Ensure the vector has the correct dimensions
    if question_vector.ndim != 1:
        raise ValueError("Question embedding must be a 1D NumPy array.")

    if question_vector.shape[0] != index.ndim:
        raise ValueError(
            f"Embedding dimension mismatch. "
            f"Question: {question_vector.shape[0]}, "
            f"Index: {index.ndim}"
        )

    # Search USearch
    matches = index.search(
        question_vector,
        count=RETRIEVAL_TOP_K
    )

    ids = [int(key) for key in matches.keys]
    distances = [float(distance) for distance in matches.distances]

    scored_ids = []

    for chunk_id, distance in zip(ids, distances):
        score = max(-1.0, min(1.0, 1.0 - distance))
        scored_ids.append((chunk_id, score))

    if not scored_ids:
        return []

    if max(score for _, score in scored_ids) < MIN_RELEVANCE_SCORE:
        return []

    rows = get_chunks_by_ids(
        [chunk_id for chunk_id, _ in scored_ids]
    )

    score_map = dict(scored_ids)

    return [
        {
            "content": content,
            "page": page,
            "score": score_map.get(chunk_id, 0.0)
        }
        for chunk_id, content, page in rows
    ]
