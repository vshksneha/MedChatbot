import os
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def build_vector_db(pdf_folder="pdfs", db_folder="faiss_index"):
    # Load PDFs
    loader = PyPDFDirectoryLoader(pdf_folder)
    documents = loader.load()

    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = text_splitter.split_documents(documents)

    # Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Create FAISS index
    db = FAISS.from_documents(docs, embeddings)

    # Save DB
    db.save_local(db_folder)
    print(f"✅ Vector DB saved at {db_folder}")

if __name__ == "__main__":
    build_vector_db()
