from logger import logger
from typing import List, Tuple


def query_chain(chain, user_input: str, chat_history: List[Tuple[str, str]] = []):
    try:
        logger.debug(f"Running chain for input: {user_input}")
        result = chain({"question": user_input, "chat_history": chat_history})
        response = {
            "response": result["answer"],
            "sources": [doc.metadata.get("source", "") for doc in result["source_documents"]]
        }
        logger.debug(f"Chain completed successfully for input: {user_input}")
        return response

    except Exception as e:
        logger.exception("Error on query chain")
        raise
