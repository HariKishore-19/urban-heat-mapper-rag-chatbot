import streamlit as st

from core.config import get_openai_api_key
from services.embedding_service import create_embedding_model
from ui.chat_interface import run_chat_interface


def main():
    try:
        get_openai_api_key()
        embedding_model = create_embedding_model()
        run_chat_interface(embedding_model)
    except Exception as error:
        st.set_page_config(page_title="Urban Heat Mapper Assistant")
        st.error(str(error))
        st.info(
            "Check your .env file and make sure you have run "
            "'python ingest.py' after adding the proposal PDF."
        )


if __name__ == "__main__":
    main()
