# RAGBOT: AI Medical Assistant

RAGBOT is a Retrieve-and-Generate (RAG) powered medical assistant designed to help users upload medical documents (PDFs), parse them, store their embeddings in a vector database, and interact with an AI chatbot to ask medical or health-related questions based on the uploaded context.

---

## 🏗️ System Architecture

RAGBOT is built using a decoupled Client-Server architecture:

```mermaid
graph TD
    User([User]) <--> Streamlit[Streamlit Frontend]
    Streamlit <-->|HTTP API| FastAPI[FastAPI Backend]
    FastAPI -->|Extracts PDF & Embeds| Gemini[Google Gemini Embeddings]
    Gemini -->|Save / Query Vectors| Pinecone[(Pinecone Vector DB)]
    FastAPI -->|Prompt & Context| Groq[ChatGroq Llama-3.3-70b]
```

- **Frontend (Client)**: Streamlit app providing a user-friendly sidebar for uploading PDFs, a chat interface for medical Q&A, and options to download chat history.
- **Backend (Server)**: FastAPI server managing endpoints, handling file storage, integrating with LangChain, generating embeddings via Google Gemini (`models/embedding-001`), and running the conversational generation chain using Groq's `llama-3.3-70b-versatile`.
- **Vector Database**: Pinecone for storing and retrieving document embeddings.

---

## ✨ Features

- **Multi-PDF Uploads**: Easily upload multiple medical records, lab reports, or books.
- **Auto-Vectorization**: Automatic PDF text extraction, chunking (using recursive character splitters), embedding generation, and Pinecone database synchronization.
- **Context-Aware Medical Q&A**: An AI chatbot (MediBot) that answers questions strictly from the uploaded document context.
- **Downloadable Chat Logs**: Quickly export your chat history as a `.txt` file.
- **Clean Streamlit UI & FastAPI Backend**: Decoupled, asynchronous, and robust with a built-in global exception handler middleware.

---

## 🛠️ Prerequisites & Installation

### 1. Environment Setup

Clone the repository and verify your python installation (Python 3.10+ recommended).

Create and activate a virtual environment in the root directory:
```bash
# Create virtual environment
python -m venv .venv

# Activate on Windows:
.venv\Scripts\activate

# Activate on macOS/Linux:
source .venv/bin/activate
```

### 2. Set Up Environment Variables

Create a `.env` file inside the `server/` directory:

```env
GOOGLE_API_KEY="your-google-gemini-api-key"
GROQ_API_KEY="your-groq-api-key"
PINECONE_API_KEY="your-pinecone-api-key"
PINECONE_INDEX_NAME="medical-index"
```

---

## 🚀 Running the Project

To run both parts of the application, follow these steps:

### 📦 Step 1: Start the FastAPI Backend

1. Navigate to the `server/` directory:
   ```bash
   cd server
   ```
2. Install the backend dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the development server using Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
   *The API will be available at `http://127.0.0.1:8000` with Swagger UI docs at `http://127.0.0.1:8000/docs`.*

---

### 💻 Step 2: Start the Streamlit Frontend

1. Navigate to the `client/` directory (open a new terminal window):
   ```bash
   cd client
   ```
2. Install streamlit (if not already installed in your virtual env):
   ```bash
   pip install streamlit requests
   ```
3. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
   *The web client will automatically open in your default browser at `http://localhost:8501`.*

---

## 🔌 API Endpoints Summary

FastAPI exposes the following key routes:

- **`POST /upload_pdfs/`**: Accepts multipart file uploads. Parses, chunks, embeds, and updates the Pinecone index.
- **`POST /ask/`**: Receives a `question` (form data) and an optional `chat_history`. Performs a vector search on Pinecone, feeds the relevant context to `llama-3.3-70b-versatile`, and returns a structured response containing the AI answer and sources.

---

## 📂 Project Structure

```
RAGBOT/
│
├── client/                     # Streamlit Frontend Web App
│   ├── components/
│   │   ├── chatUI.py           # Chat UI and conversation logic
│   │   ├── history_download.py # Chat history download utility
│   │   └── upload.py           # Sidebar component for PDF upload
│   ├── utils/
│   │   └── api.py              # API calls to the FastAPI backend
│   ├── app.py                  # Main Entry point for Streamlit
│   └── config.py               # Frontend configuration (API_URL)
│
├── server/                     # FastAPI Backend Server
│   ├── middlewares/
│   │   └── exception_handlers.py # Global exception handling middleware
│   ├── modules/
│   │   ├── llm.py              # LLM Conversational retrieval chain configuration
│   │   ├── load_vectorstore.py # PDF chunking, embedding, and Pinecone loading
│   │   ├── pdf_handlers.py     # File saving utilities
│   │   └── query_handlers.py   # RAG chain query orchestrator
│   ├── routes/
│   │   ├── ask_question.py     # Q&A route
│   │   └── upload_pdfs.py      # PDF upload route
│   ├── logger.py               # Configured project logger
│   ├── main.py                 # FastAPI Application Entrypoint
│   └── requirements.txt        # Server dependencies
│
└── README.md                   # Project documentation
```