import streamlit as st
from google import genai

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("My AI chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []
    
if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(model="gemini-3.5-flash-lite")
    
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["text"])
        
question = st.chat_input("Ask me anything")

if question:
    with st.chat_message("user"):
        st.write(question)
    st.session_state.messages.append({"role": "user", "text": question})
    
    response = st.session_state.chat.send_message(question)

    with st.chat_message("assistant"):
        st.write(response.text)
    st.session_state.messages.append({"role": "assistant", "text":
        response.text})