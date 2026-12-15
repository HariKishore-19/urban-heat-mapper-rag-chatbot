from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from core.config import CHUNK_OVERLAP, CHUNK_SIZE
from core.paths import PDF_PATH


def load_and_split_pdf():
    """Load the proposal PDF and return text chunks with page metadata."""
    if not PDF_PATH.exists():
        raise FileNotFoundError(
            f"Proposal PDF not found: {PDF_PATH}\n"
            "Place urban_heat_mapper_proposal.pdf inside the data folder."
        )

    pages = PyPDFLoader(str(PDF_PATH)).load()                       #str obj load, reurn doc
    pages = [page for page in pages if page.page_content.strip()] #skip

    if not pages:
        raise ValueError("The PDF was opened, but no readable text was extracted.") #no text

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
        add_start_index=True,
    )
    chunks = splitter.split_documents(pages)            #divide

    if not chunks:
        raise ValueError("No text chunks were created from the proposal PDF.")  # check it

    return chunks
