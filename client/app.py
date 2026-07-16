import streamlit as st
from components.upload import render_uploaded
from components.history_download import render_history_download
from components.chatUI import render_chat

st.set_page_config(page_title="AI Medical Assistant", layout="wide")
st.title("Medical Assistant Chatbot")

render_uploaded()
render_chat()
render_history_download()