# 📘 Basic RAG System

## 📌 Overview

This is a **Basic Retrieval-Augmented Generation (RAG) System** built using **FastAPI, LangChain, ChromaDB, Ollama Embeddings, and Groq LLM**.

The application allows users to upload documents such as **PDF, Word, or Excel files**, process them into embeddings, store them in a local vector database, and ask questions based on the uploaded content.

The system retrieves the most relevant document chunks from ChromaDB and sends the contextual information to the LLM to generate accurate answers.

---

# 🚀 Features

- 📂 Upload and process:
  - PDF files
  - Word documents
  - Excel files

- ✂️ Automatic:
  - Document loading
  - Text chunking
  - Embedding generation
  - Vector storage

- 🔍 Semantic search using ChromaDB

- 🤖 Question Answering using:
  - Groq LLM
  - Retrieval-Augmented Generation (RAG)

- 📊 View stored vector metadata and chunk information

- 💾 Local vector database persistence

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| FastAPI | Backend API |
| LangChain | RAG Pipeline |
| ChromaDB | Vector Database |
| Ollama | Embedding Model |
| Groq API | LLM Inference |
| Uvicorn | FastAPI Server |
| HTML/CSS/JavaScript | Frontend UI |

---

# 🧠 Architecture Flow

```text
User Uploads Document
        ↓
Document Loader
        ↓
Text Chunking
        ↓
Embedding Generation
        ↓
Store in ChromaDB
        ↓
User Query
        ↓
Similarity Search
        ↓
Relevant Chunks Retrieved
        ↓
Groq LLM
        ↓
Final Answer Generated
```

---

# 📁 Supported File Types

- `.pdf`
- `.docx`
- `.doc`
- `.xlsx`
- `.xls`

---

# 📂 Project Structure

```bash
Basic RAG System/
│
├── app.py
├── requirements.txt
├── .env
├── chroma_db/
├── data/
├── static/
│   └── index.html
└── README.md
```

---

# ⚙️ Setup Instructions

## 1️⃣ Clone Repository

```bash
git clone <your-github-repo-url>
cd "Basic RAG System"
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment (Windows)

```bash
.venv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

# 🦙 Ollama Setup

Install Ollama:

https://ollama.com

Pull embedding model:

```bash
ollama pull nomic-embed-text
```

Start Ollama before running the application.

---

# 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com

---

# ▶️ Run Application

```bash
python app.py
```

Application runs at:

```text
http://127.0.0.1:8500
```

---

# 📡 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/upload` | POST | Upload and process documents |
| `/query` | POST | Ask questions from uploaded documents |
| `/vectors` | GET | View stored vector metadata |

---

# 📋 Example Workflow

## 📂 Upload Document

- Upload PDF/Word/Excel file
- System creates chunks and embeddings
- Data stored in ChromaDB

---

## ❓ Ask Questions

Example:

```text
What are the login requirements mentioned in the document?
```

System retrieves relevant chunks and generates contextual answers.

---

# 🧩 Key Concepts Used

## 🔹 Retrieval-Augmented Generation (RAG)

RAG improves LLM responses by retrieving relevant information from external documents before generating answers.

---

## 🔹 Vector Database

ChromaDB stores embeddings for semantic similarity search.

---

## 🔹 Embeddings

Text is converted into numerical vector representations using Ollama embedding model.

---

# 📸 Screenshots

## Application UI

_Add your project screenshots here_

```text
Example:
screenshots/homepage.png
screenshots/upload.png
screenshots/query.png
```

---

# 🚀 Future Improvements

- Multi-document chat
- Chat history memory
- User authentication
- Cloud vector database
- Citation-based answers
- Streaming responses
- Docker deployment
- Role-based access

---

# 👩‍💻 Author

### Manjusha

AI/LLM Project – Basic RAG System

---

# ⭐ Acknowledgements

- LangChain
- ChromaDB
- Ollama
- Groq
- FastAPI

---