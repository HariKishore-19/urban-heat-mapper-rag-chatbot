import os
from dotenv import load_dotenv

# Load values from the .env file in the project root.
load_dotenv()

OPENAI_CHAT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_EMBEDDING_MODEL = os.getenv(
    "OPENAI_EMBEDDING_MODEL",
    "text-embedding-3-small",
)

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "900"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))

RETRIEVAL_TOP_K = int(os.getenv("RETRIEVAL_TOP_K", "5"))
MIN_RELEVANCE_SCORE = float(os.getenv("MIN_RELEVANCE_SCORE", "0.25"))


def get_openai_api_key() -> str:
    """Return the API key or raise a clear configuration error."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_api_key_here":
        raise RuntimeError(
            "OPENAI_API_KEY is missing. Add your key to the project .env file."
        )
    return api_key


def validate_settings() -> None:
    """Check document-splitting and retrieval settings before ingestion."""
    if CHUNK_SIZE <= 0:
        raise ValueError("CHUNK_SIZE must be greater than 0.")
    if CHUNK_OVERLAP < 0 or CHUNK_OVERLAP >= CHUNK_SIZE:
        raise ValueError("CHUNK_OVERLAP must be >= 0 and smaller than CHUNK_SIZE.")
    if RETRIEVAL_TOP_K <= 0:
        raise ValueError("RETRIEVAL_TOP_K must be greater than 0.")
    if not 0.0 <= MIN_RELEVANCE_SCORE <= 1.0:
        raise ValueError("MIN_RELEVANCE_SCORE must be between 0 and 1.")
