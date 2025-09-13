import os
import streamlit as st
from build_db import build_vector_db
from query_db import get_qa_chain, ask_question

st.set_page_config(page_title="🩺 MedChatbot", layout="wide")

st.title("🩺 MedChatbot")
st.write("Ask me medical questions, with or without PDFs.")

# Sidebar for uploading PDFs
st.sidebar.header("📂 Upload PDFs")
uploaded_files = st.sidebar.file_uploader("Upload medical PDFs", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    os.makedirs("pdfs", exist_ok=True)
    for file in uploaded_files:
        with open(os.path.join("pdfs", file.name), "wb") as f:
            f.write(file.read())
    st.sidebar.success("PDFs uploaded. Rebuilding database...")
    build_vector_db()

# Load QA chain
qa_chain = None
if os.path.exists("faiss_index"):
    qa_chain = get_qa_chain()

# Chat UI
if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query := st.chat_input("Type your medical question..."):
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        if qa_chain:
            response = ask_question(query, qa_chain)
        else:
            response = "Please upload PDFs first or ask general medical questions."
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
