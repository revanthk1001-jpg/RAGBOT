import streamlit as st
from utils.api import ask_questions


def render_chat():
    st.subheader("chat with your assistant")

    if "messages" not in st.session_state:
        st.session_state.messages=[]

    # render existing chat history
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).markdown(msg["content"])

    # input and response
    user_input=st.chat_input("Type your question....")
    if user_input:
        st.chat_message('user').markdown(user_input)
        st.session_state.messages.append({"role":"user","content":user_input})

        # Build chat history as list of (user, assistant) tuples from session state
        history = []
        msgs = st.session_state.messages
        for i in range(0, len(msgs) - 1, 2):
            if msgs[i]["role"] == "user" and i + 1 < len(msgs) and msgs[i+1]["role"] == "assistant":
                history.append((msgs[i]["content"], msgs[i+1]["content"]))

        response = ask_questions(user_input, history)
        if response.status_code==200:
            data=response.json()
            if not data:
                st.error("Received empty response from server.")
                return
            answer=data.get('response', 'No response returned.')
            sources=data.get("sources",[]) 
            st.chat_message("assistant").markdown(answer)
            st.session_state.messages.append({"role":"assistant","content":answer})
        else:
            error_msg = response.json().get("error", response.text) if response.content else response.text
            st.error(f"Error: {error_msg}")     
