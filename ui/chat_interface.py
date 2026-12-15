import streamlit as st

from services.chatbot_service import answer_question, create_chat_model


def run_chat_interface(embedding_model):
    st.set_page_config(
        page_title="Urban Heat Mapper Assistant",
        page_icon="🌡️",
        layout="centered",
    )
    st.title("🌡️ Urban Heat Mapper Assistant")
    st.caption("Ask questions about the Urban Heat Mapper project proposal.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "chat_model" not in st.session_state:
        st.session_state.chat_model = create_chat_model()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask a question about the proposal...")
    if question:
        st.session_state.messages.append({
            "role": "user",
            "content": question,
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Searching the proposal..."):
                answer, pages = answer_question(
                    question=question,
                    chat_history=st.session_state.messages[:-1],
                    embedding_model=embedding_model,
                    chat_model=st.session_state.chat_model,
                )
                st.markdown(answer)
                if pages:
                    st.caption("Source PDF page(s): " + ", ".join(map(str, pages)))

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
        })

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
