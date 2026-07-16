from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_groq import ChatGroq

import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def get_llm_chain(retriever):
    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name='llama-3.3-70b-versatile'
    )

    # Prompt used to generate a standalone question from follow-up queries
    condense_prompt = PromptTemplate(
        input_variables=["chat_history", "question"],
        template="""Given the conversation history below and a follow-up question, rephrase the follow-up question to be a standalone question that contains all necessary context.

Chat History:
{chat_history}

Follow-up Question: {question}

Standalone Question:"""
    )

    # Prompt used to answer the standalone question using retrieved context
    qa_prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""You are **MediBot**, an AI powered assistant trained to help users understand medical documents and health related questions.
Your job is to provide clear, accurate and helpful responses based **only on the provided context**.

**Context**: {context}
**User Question**: {question}

**Answer**:
- Respond in a calm, factual, and respectful tone.
- Use simple explanations when needed.
- If the context does not contain the answer, say: "I'm sorry, but I couldn't find relevant information in the provided documents."
- Do NOT make up facts.
- Do NOT give medical advice or diagnoses.
"""
    )

    return ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        return_source_documents=True,
        condense_question_prompt=condense_prompt,
        combine_docs_chain_kwargs={"prompt": qa_prompt}
    )

