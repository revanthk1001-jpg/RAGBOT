import requests
import json
from config import API_URL


def upload_pdfs_api(files):
    files_payload = [("files", (f.name, f.read(), "application/pdf")) for f in files]
    return requests.post(f"{API_URL}/upload_pdfs/", files=files_payload)


def ask_questions(question, chat_history=None):
    payload = {
        "question": question,
        "chat_history": json.dumps(chat_history or [])
    }
    return requests.post(f"{API_URL}/ask/", data=payload)
