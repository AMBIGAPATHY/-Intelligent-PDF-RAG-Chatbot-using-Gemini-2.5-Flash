import streamlit as st
from pdf_processor import build_faiss_from_pdfs
from rag import generate_answer

st.set_page_config(page_title="AMBIGAPATHY's CHATBOT", layout="wide")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("Upload PDFs")

    uploaded_files = st.file_uploader(
        "Drag and drop files here",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process PDFs"):
        if uploaded_files:
            build_faiss_from_pdfs(uploaded_files)
            st.success("PDFs processed successfully!")
        else:
            st.error("Please upload at least one PDF.")

# ---------------- MAIN AREA ----------------
st.markdown(
    "<h1 style='color:white;'>AMBIGAPATHY's CHATBOT</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Ask a Question"):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = generate_answer(prompt)
            st.markdown(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )