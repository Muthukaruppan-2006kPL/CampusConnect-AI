
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv


# =========================================================
# 1. APPLICATION CONFIGURATION
# =========================================================

load_dotenv()

st.set_page_config(
    page_title="CampusConnect AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_DIR = Path("data")
UPLOAD_DIR = DATA_DIR / "uploads"

DATA_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# =========================================================
# 2. LAZY-LOAD AND CACHE LANGGRAPH
# =========================================================

@st.cache_resource
def get_chat_graph():

    # Import only when the chatbot needs to run.
    from src.agents.graph import build_graph

    return build_graph()


def rebuild_chatbot():

    from src.agents.graph import rebuild_knowledge_base

    with st.spinner("Updating the knowledge base..."):
        rebuild_knowledge_base()

    # Clear the previously compiled graph.
    get_chat_graph.clear()


# =========================================================
# 3. PDF HELPER FUNCTIONS
# =========================================================

def list_pdf_files():

    pdf_files = []

    for folder in [DATA_DIR, UPLOAD_DIR]:

        if not folder.exists():
            continue

        for pdf_path in folder.glob("*.pdf"):

            if (
                pdf_path.is_file()
                and pdf_path.stat().st_size > 0
                and pdf_path not in pdf_files
            ):
                pdf_files.append(pdf_path)

    return sorted(
        pdf_files,
        key=lambda path: path.name.lower()
    )


def save_uploaded_pdf(uploaded_file):

    if uploaded_file is None:
        raise ValueError("Please select a PDF first.")

    pdf_bytes = uploaded_file.getvalue()

    if not pdf_bytes:
        raise ValueError("The selected PDF is empty.")

    if not pdf_bytes.startswith(b"%PDF-"):
        raise ValueError("The selected file is not a valid PDF.")

    safe_name = Path(uploaded_file.name).name

    if not safe_name.lower().endswith(".pdf"):
        raise ValueError("Please upload a PDF file.")

    file_path = UPLOAD_DIR / safe_name

    with file_path.open("wb") as file:
        file.write(pdf_bytes)

    if file_path.stat().st_size == 0:
        raise ValueError("The PDF could not be saved.")

    return file_path


# =========================================================
# 4. RESULT HELPER FUNCTIONS
# =========================================================

def get_answer_text(result):

    answer = (
        result.get("answer")
        or result.get("response")
        or result.get("output")
    )

    if isinstance(answer, str) and answer.strip():
        return answer

    return (
        "I could not generate an answer. "
        "Please try asking your question again."
    )


def get_sources(result):

    sources = (
        result.get("retrieved_documents")
        or result.get("sources")
        or result.get("documents")
        or []
    )

    if isinstance(sources, (str, dict)):
        return [sources]

    return list(sources)


def display_sources(sources):

    if not sources:
        st.caption("No document sources were needed or retrieved.")
        return

    with st.expander("📚 View sources"):

        for index, source in enumerate(sources, start=1):

            if isinstance(source, dict):

                source_name = (
                    source.get("source")
                    or source.get("file_name")
                    or source.get("filename")
                    or "Unknown source"
                )

                page = source.get("page")

                content = (
                    source.get("text")
                    or source.get("content")
                    or source.get("page_content")
                    or ""
                )

                st.markdown(
                    f"**{index}. {source_name}**"
                )

                if page is not None:
                    st.caption(f"Page: {page}")

                if content:
                    st.write(str(content)[:1200])

            else:
                st.markdown(
                    f"**{index}. {str(source)[:1200]}**"
                )


# =========================================================
# 5. INITIALIZE CHAT HISTORY
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# =========================================================
# 6. SIDEBAR
# =========================================================

with st.sidebar:

    st.title("📚 Knowledge Base")

    st.write(
        "Upload campus PDF documents to add "
        "them to the AI knowledge base."
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
        help="Upload a non-empty PDF document.",
        key="campus_pdf_uploader"
    )

    if uploaded_file is not None:

        st.success(
            f"Selected: {uploaded_file.name}"
        )

        st.caption(
            f"File size: {uploaded_file.size / 1024:.1f} KB"
        )

    if st.button(
        "📥 Add PDF to Knowledge Base",
        use_container_width=True,
        disabled=uploaded_file is None
    ):

        try:

            saved_path = save_uploaded_pdf(
                uploaded_file
            )

            st.success(
                f"PDF saved: {saved_path.name}"
            )

            rebuild_chatbot()

            st.success(
                "Knowledge base updated successfully!"
            )

            st.rerun()

        except Exception as error:

            st.error(
                "The PDF could not be added."
            )

            st.exception(error)

    st.divider()

    st.subheader("📄 Available PDF Files")

    pdf_files = list_pdf_files()

    if pdf_files:

        for pdf_path in pdf_files:
            st.caption(f"📄 {pdf_path.name}")

    else:
        st.info("No PDF files found.")

    st.divider()

    st.subheader("⚙️ RAG Pipeline")

    st.markdown(
        """
        1. 📄 PDF Loading
        2. ✂️ Text Chunking
        3. 🔎 Vector Search
        4. 📝 BM25 Keyword Search
        5. 🔀 Hybrid Search (RRF)
        6. 🎯 Cross-Encoder Reranking
        7. 🤖 LangGraph + Groq
        """
    )

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()


# =========================================================
# 7. MAIN PAGE
# =========================================================

st.title("🎓 CampusConnect AI")

st.caption(
    "Intelligent Campus Services Chatbot using Advanced RAG"
)

st.markdown(
    """
    Ask questions about information contained in the
    uploaded documents. Answers depend on the available
    knowledge base.
    """
)

if not os.getenv("GROQ_API_KEY"):

    st.warning(
        "GROQ_API_KEY was not found. "
        "Please check your .env file."
    )


# =========================================================
# 8. DISPLAY CHAT HISTORY
# =========================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if (
            message["role"] == "assistant"
            and message.get("sources")
        ):
            display_sources(message["sources"])


# =========================================================
# 9. CHATBOT QUESTION AND ANSWER
# =========================================================

prompt = st.chat_input(
    "Ask a question about campus services..."
)

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "Searching documents and generating an answer..."
            ):

                chat_graph = get_chat_graph()

                result = chat_graph.invoke({
                    "question": prompt
                })

                answer = get_answer_text(result)

                sources = get_sources(result)

            st.markdown(answer)

            display_sources(sources)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })

        except Exception as error:

            error_message = (
                "Sorry, I encountered an error while "
                "processing your question. Please check "
                "the terminal for details."
            )

            st.error(error_message)
            st.exception(error)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "sources": []
            })
