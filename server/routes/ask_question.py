import os
import json
from fastapi import APIRouter, Form
from fastapi.responses import JSONResponse
from modules.llm import get_llm_chain
from modules.query_handlers import query_chain
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone
from typing import List, Tuple
from logger import logger
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()


class SimpleRetriever(BaseRetriever):
    """A minimal retriever that returns a fixed list of documents."""

    _docs: List[Document] = []

    def __init__(self, documents: List[Document]):
        super().__init__()
        self._docs = documents

    def _get_relevant_documents(self, query: str) -> List[Document]:
        return self._docs


@router.post('/ask/')
async def ask_question(
    question: str = Form(...),
    chat_history: str = Form(default="[]")  # JSON-encoded list of [user, assistant] pairs
):
    try:
        logger.info(f"User query: {question}")

        # Parse chat history from JSON string sent by client
        history: List[Tuple[str, str]] = [
            (turn[0], turn[1]) for turn in json.loads(chat_history)
        ]

        # Embed model + Pinecone setup
        pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
        index = pc.Index(os.getenv("PINECONE_INDEX_NAME", "medical-index"))
        embed_model = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
        embedded_query = embed_model.embed_query(question)
        res = index.query(vector=embedded_query, top_k=3, include_metadata=True)

        docs = [
            Document(
                page_content=match["metadata"].get("text", ""),
                metadata=match["metadata"]
            ) for match in res["matches"]
        ]

        retriever = SimpleRetriever(docs)
        chain = get_llm_chain(retriever)
        result = query_chain(chain, question, history)

        logger.info("Query successful")
        return result

    except Exception as e:
        logger.exception("Error processing question")
        return JSONResponse(status_code=500, content={"error": str(e)})