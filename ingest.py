from core.config import validate_settings
from services.document_service import load_and_split_pdf
from services.embedding_service import create_embedding_model
from services.vector_store_service import save_chunks_and_vectors


def main():
    validate_settings()
    print("1/3 Loading and splitting the proposal PDF...")
    chunks = load_and_split_pdf()
    print(f"Created {len(chunks)} text chunks.")

    print("2/3 Creating embeddings...")
    embedding_model = create_embedding_model()
    texts = [chunk.page_content for chunk in chunks]
    vectors = embedding_model.embed_documents(texts)
    print(f"Created {len(vectors)} embeddings.")

    print("3/3 Saving vectors and PDF text...")
    save_chunks_and_vectors(chunks, vectors)
    print("Ingestion completed successfully.")
    print("You can now start the app with: streamlit run app.py")


if __name__ == "__main__":
    main()
