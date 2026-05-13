Build a full working local RAG system with the following requirements:

1. Backend:

* Use Python with FastAPI
* Use ChromaDB as a local vector database
* Use Nomic embedding model (nomic-embed-text)
* Store embeddings locally in a "chroma_db" folder

2. File Handling:

* Create a folder named "data"
* Allow ingestion of files (PDF, Word, Excel)
* Extract text from files
* Chunk text into smaller pieces (size ~500 tokens, overlap 50)

3. Embedding + Storage:

* Generate embeddings using Nomic embeddings
* Store chunks with metadata (chunk id, source file, page number if possible)

4. Retrieval:

* Accept user query via API
* Retrieve top 5 most relevant chunks from ChromaDB
* Return:

  * Retrieved chunks
  * Similarity scores

5. LLM Integration:

* Integrate Groq API
* Use an OpenGPT / LLaMA-based model/  openai/gpt-oss-120b
 GROQ_API_KEY=your_api_key_here
* Send retrieved chunks + query as context
* Return generated answer

6. Frontend:

* Create a single HTML file with:

  * File upload section
  * Display uploaded document
  * Show all chunks created
  * Input box for user query
  * Display answer

7. Visualization:

* Highlight retrieved chunks used for answering
* Show which chunk IDs were selected
* Display similarity scores
* Show a simple flow diagram:
  Query → Embedding → Retrieval → LLM → Answer

8. Bonus:

* Add a section to display stored vectors metadata
* Show chunk-to-source mapping

9. Keep everything simple and runnable locally.

Output:

* Full backend code
* HTML + JS frontend
* Instructions to run locally
