import os
import shutil
import uuid
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
import uvicorn

from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, UnstructuredExcelLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from groq import Groq

# -------------------------------
# Create required directories
# -------------------------------
os.makedirs("data", exist_ok=True)
os.makedirs("chroma_db", exist_ok=True)

# -------------------------------
# FastAPI app
# -------------------------------
app = FastAPI(title="Basic RAG System")

# ✅ Serve Frontend (IMPORTANT)
@app.get("/")
async def serve_ui():
    return FileResponse("static/index.html")

# -------------------------------
# Enable CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Groq Config
# -------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

groq_client = Groq(api_key=GROQ_API_KEY)

# ✅ Working model (latest stable)
GROQ_MODEL = "llama-3.1-8b-instant"

# -------------------------------
# Embeddings (Nomic via Ollama)
# -------------------------------
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# -------------------------------
# Chroma DB
# -------------------------------
vectorstore = Chroma(
    collection_name="rag_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# -------------------------------
# Text Splitter
# -------------------------------
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=200,
    length_function=len
)

# =====================================================
# 📂 Upload API
# =====================================================
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    import traceback

    try:
        print("📂 Upload started:", file.filename)

        file_path = f"data/{file.filename}"

        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        print("✅ File saved at:", file_path)

        # Choose loader
        if file.filename.lower().endswith(".pdf"):
            loader = PyPDFLoader(file_path)

        elif file.filename.lower().endswith((".docx", ".doc")):
            loader = Docx2txtLoader(file_path)

        elif file.filename.lower().endswith((".xlsx", ".xls")):
            loader = UnstructuredExcelLoader(file_path)

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported file format. Please upload PDF, Word, or Excel files."
            )

        # Load document
        documents = loader.load()
        print(f"📄 Loaded {len(documents)} documents")

        # Chunking
        chunks = text_splitter.split_documents(documents)
        print(f"✂️ Created {len(chunks)} chunks")

        ids = []
        chunk_data = []

        for chunk in chunks:
            chunk_id = str(uuid.uuid4())
            ids.append(chunk_id)

            chunk.metadata["source"] = file.filename
            chunk.metadata["page"] = chunk.metadata.get("page", 0)
            chunk.metadata["chunk_id"] = chunk_id

            chunk_data.append({
                "chunk_id": chunk_id,
                "text": chunk.page_content,
                "metadata": chunk.metadata
            })

        # Store in Chroma
        vectorstore.add_documents(documents=chunks, ids=ids)

        print("✅ Stored in ChromaDB")

        return JSONResponse(content={
            "message": f"Successfully processed {file.filename}",
            "num_chunks": len(chunks),
            "chunks": chunk_data
        })

    except Exception as e:
        print("❌ ERROR OCCURRED:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# =====================================================
# ❓ Query API
# =====================================================
@app.post("/query")
async def query_rag(query: str = Form(...)):

    try:
        results = vectorstore.similarity_search_with_score(query, k=5)
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})

    if not results:
        return {"answer": "No relevant documents found.", "retrieved_chunks": []}

    context = ""
    retrieved_chunks = []

    for doc, score in results:
        context += f"\n\n{doc.page_content}"

        retrieved_chunks.append({
            "chunk_id": doc.metadata.get("chunk_id", "unknown"),
            "text": doc.page_content,
            "score": float(score),
            "metadata": doc.metadata
        })

    prompt = f"""
You are a helpful assistant.

Use the below context to answer the question.
If answer not found, say "I don't know".

Context:
{context}

Question: {query}
Answer:
"""

    try:
        chat_completion = groq_client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=GROQ_MODEL,
        )

        answer = chat_completion.choices[0].message.content

    except Exception as e:
        answer = f"Error from Groq: {str(e)}"

    return {
        "answer": answer,
        "retrieved_chunks": retrieved_chunks
    }


# =====================================================
# 📊 View Stored Vectors
# =====================================================
@app.get("/vectors")
async def get_vectors():
    try:
        data = vectorstore.get()

        vectors = []
        for i in range(len(data["ids"])):
            vectors.append({
                "id": data["ids"][i],
                "metadata": data["metadatas"][i],
                "document": data["documents"][i]
            })

        return {"vectors": vectors}

    except Exception as e:
        return {"error": str(e)}


# =====================================================
# 🚀 Run App
# =====================================================
if __name__ == "__main__":
    print("🚀 Running at http://127.0.0.1:8500")
    uvicorn.run("app:app", host="0.0.0.0", port=8500, reload=True)