# 🚀 Financial PDF RAG Chatbot using Gemini 2.5 Flash

A Retrieval-Augmented Generation (RAG) based intelligent chatbot that
analyzes uploaded PDF documents and answers contextual questions ---
including extracting precise numeric financial values.

This project demonstrates how Large Language Models (LLMs) can be
combined with vector search to build practical AI systems for real-world
document intelligence.

------------------------------------------------------------------------

## 📌 Project Overview

This application allows users to:

-   📄 Upload PDF documents (bank statements, invoices,
    reports, every thing in the format)
-   🔎 Process and index documents using FAISS vector search
-   💬 Ask natural language questions
-   🔢 Extract exact numeric values and all string data also (₹ amounts, credits, totals)
-   ⚡ Generate contextual answers using Google Gemini 2.5 Flash

The system ensures responses are grounded strictly in document content
using RAG architecture.

------------------------------------------------------------------------

## 🧠 Architecture

PDF Upload\
↓\
Text Extraction (pdfplumber)\
↓\
Chunking (Overlapping segments)\
↓\
Embeddings (SentenceTransformers)\
↓\
FAISS Vector Index\
↓\
Hybrid Retrieval (Keyword + Semantic Search)\
↓\
Gemini 2.5 Flash (Answer Generation)

------------------------------------------------------------------------

## 🛠️ Tech Stack

  Component          Technology
  ------------------ -----------------------------------------
  Frontend           Streamlit
  LLM                Google Gemini 2.5 Flash
  Embeddings         all-MiniLM-L6-v2 (SentenceTransformers)
  Vector Database    FAISS
  PDF Processing     pdfplumber
  Backend Language   Python

------------------------------------------------------------------------

## ✨ Key Features

-   ✔ Chunk-based semantic indexing\
-   ✔ Hybrid keyword + vector search\
-   ✔ Accurate numeric extraction from financial documents\
-   ✔ Context-restricted prompting (reduces hallucinations)\
-   ✔ Lazy FAISS loading (prevents startup crashes)\
-   ✔ API quota handling\
-   ✔ Clean interactive Streamlit UI

------------------------------------------------------------------------

## ⚙️ Installation

### 1️⃣ Clone the repository

git clone https://github.com/your-username/financial-rag-chatbot.git\
cd financial-rag-chatbot

### 2️⃣ Create Virtual Environment

python -m venv .venv\
.venv`\Scripts`{=tex}`\activate  `{=tex}\# Windows

### 3️⃣ Install Dependencies

pip install -r requirements.txt

### 4️⃣ Configure Environment Variables

Create a `.env` file:

GEMINI_API_KEY=your_api_key_here\
GEMINI_MODEL=gemini-2.5-flash\
TOP_K=4\
TEMPERATURE=0.2\
MAX_OUTPUT_TOKENS=512

### 5️⃣ Run the Application

streamlit run app.py

------------------------------------------------------------------------

## 📊 How It Works

1.  PDFs are uploaded via the Streamlit UI.
2.  Text is extracted and split into overlapping chunks.
3.  Each chunk is converted into vector embeddings.
4.  FAISS stores vectors for similarity search.
5.  User queries are embedded and matched against stored vectors.
6.  Retrieved context is passed to Gemini for answer generation.
7.  The model responds using document-grounded information.

------------------------------------------------------------------------

## 🎯 Why This Project Matters

Many AI systems struggle with:

-   Numeric precision\
-   Financial data extraction\
-   Context grounding\
-   Reducing hallucination

This project addresses those challenges using a robust RAG pipeline
optimized for financial document analysis.

------------------------------------------------------------------------

## 👨‍💻 Developer

**Ambigapathy S**

-   AI & Machine Learning Enthusiast and worked as a AI Engineer\
-   Focus: LLMs, RAG Systems, AI Automation, NLP Related tasks\
-   LinkedIn: https://www.linkedin.com/in/ambigapathy-s/
-   GitHub: https://github.com/AMBIGAPATHY

------------------------------------------------------------------------

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
