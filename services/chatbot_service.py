from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from core.config import OPENAI_CHAT_MODEL, get_openai_api_key
from prompts.answer_prompt import ANSWER_SYSTEM_PROMPT
from prompts.question_prompt import QUESTION_REWRITE_PROMPT
from services.retrieval_service import retrieve_relevant_chunks


UNAVAILABLE_ANSWER = (
    "The information is not available in the provided Urban Heat Mapper "
    "project proposal."
)


def create_chat_model():
    return ChatOpenAI(
        model=OPENAI_CHAT_MODEL,
        temperature=0,
        api_key=get_openai_api_key(),
    )


def rewrite_follow_up_question(question: str, chat_history: list, chat_model) -> str:
    """Resolve references such as 'what about its objectives?' using history."""
    if not chat_history:
        return question

    history_text = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in chat_history[-8:]
    )
    response = chat_model.invoke([
        SystemMessage(content=QUESTION_REWRITE_PROMPT),
        HumanMessage(content=f"Conversation:\n{history_text}\n\nNew question: {question}"),
    ])
    return response.content.strip()


def answer_question(question: str, chat_history: list, embedding_model, chat_model):
    """Answer only from retrieved proposal content; otherwise refuse."""
    standalone_question = rewrite_follow_up_question(
        question, chat_history, chat_model
    )

    retrieved = retrieve_relevant_chunks(standalone_question, embedding_model)
    if not retrieved:
        return UNAVAILABLE_ANSWER, []

    context_parts = []
    for item in retrieved:
        page_label = item["page"] + 1 if isinstance(item["page"], int) else "Unknown"
        context_parts.append(
            f"[PDF page {page_label}]\n{item['content']}"
        )
    context = "\n\n".join(context_parts)

    response = chat_model.invoke([
        SystemMessage(content=ANSWER_SYSTEM_PROMPT),
        HumanMessage(content=(
            f"Question: {standalone_question}\n\n"
            f"Retrieved proposal content:\n{context}\n\n"
            "Answer using only the retrieved proposal content."
        )),
    ])

    answer = response.content.strip()
    if not answer:
        answer = UNAVAILABLE_ANSWER

    pages = sorted({
        item["page"] + 1
        for item in retrieved
        if isinstance(item["page"], int)
    })
    return answer, pages
