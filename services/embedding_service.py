from langchain_openai import OpenAIEmbeddings

from core.config import OPENAI_EMBEDDING_MODEL, get_openai_api_key


def create_embedding_model() -> OpenAIEmbeddings:
    """Create the embedding client used for documents and user questions."""
    return OpenAIEmbeddings(
        model=OPENAI_EMBEDDING_MODEL,
        api_key=get_openai_api_key(),
    )
