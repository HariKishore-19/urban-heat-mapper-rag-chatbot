from pathlib import Path

# Project root is the parent directory of this core folder.
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
PDF_PATH = DATA_DIR / "urban_heat_mapper_proposal.pdf"

VECTOR_DB_DIR = BASE_DIR / "usearch_db"
INDEX_PATH = VECTOR_DB_DIR / "proposal.usearch"
SQLITE_PATH = VECTOR_DB_DIR / "chunks.sqlite3"
