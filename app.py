#chatbot
import streamlit as st

st.set_page_config(
    page_title="LeAI Chatbot",
    page_icon="🤖"
)


col1,col2 = st.columns([1,4])

with col1:
    st.image("images/Albea Logo.png", width=150)

with col2:
    st.title(":blue[LeAI Chatbot, Jose Leal Assistant]")
    st.write("¡Hello! I am your virtual assistant, I was created from Jose Leal, feel free to ask whatever you want, I'm always happy to help.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for messages in st.session_state.messages:
    with st.chat_message(messages["role"]):
        st.write(messages["content"])

Question = st.chat_input("Escribe tu pregunta...")

if Question:

    st.session_state.messages.append({
        "role": "user",
        "content": Question
    })

    with st.chat_message("user"):
        st.write(Question)

    text = Question.lower()

    if "hi" in text:
        answer = "¡Hello! ¿how are you?"

    elif "name" in text:
        answer = "I am the chatbor of Jose Leal"

    elif "python" in text:
        answer = "Python is a programming lenguage."

    else:
        answer = "Still learning🤖"

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

