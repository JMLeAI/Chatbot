#chatbot
import streamlit as st

from npl_model import detect_intentions, get_answer
from vision_model import analyze_image
from PIL import Image

st.set_page_config(
    page_title="LeAI Chatbot",
    page_icon="🤖"
)

col1,col2 = st.columns([1,4])

with col1:
    st.image("images/Albea Logo.png", width=350)

st.title(":blue[LeAI Chatbot, Jose Leal Assistant]")
st.write("¡Hello! I am your virtual assistant, I was created from Jose Leal, feel free to ask whatever you want, I'm always happy to help.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for messages in st.session_state.messages:
    with st.chat_message(messages["role"]):
        st.write(messages["content"])

Question = st.chat_input("Ask your question...")

#Predetermined Question 
answer = "I do not know how to answer that yet, but I'm still learning, hope Jose can imrpove me to help you with better answers:)"

"""
if Question:

    st.session_state.messages.append({
        "role": "user",
        "content": Question
    })

    with st.chat_message("user"):
        st.write(Question)

    text = Question.lower()

    intentions = detect_intentions(Question)

    if intentions == "Greeting":
        answer = "Hello!, I am LeAI, How are you?"

    elif intentions == "Name":
        answer = "I am LeAI, Jose Leal's assistant"
        
    elif intentions == "Feeling":
        answer = "I am doing good, and hope you too!, feel free to ask me what ever you want"

    elif intentions == "Python":
        answer = "Python is a programming language, actually I was develop there."

    elif intentions == "Unknown":
        answer = "I am sorry, I do not undertand your question yet, but I'm still learning, hope Jose can imrpove me to help you with better answers:)"
    else:
        answer = "I do not know how to answer that yet, but I'm still learning, hope Jose can imrpove me to help you with better answers:)"
    

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
"""

intentions = detect_intentions(Question)

answer = get_answer(intentions)

st.divider()

st.subheader("👀 - LeAI Computer Vision")

uploaded_image = st.file_uploader(
    "Upload an image",
    type=["jpg","jpeg","png"]
)

if uploaded_image is not None:
    image = Image.open(uploaded_image)
    st.image(
     image,
     caption="Uploaded image",
     width=300
    )

if st.button("Analyze image"):
    with st.spinner("LeAI is analyzing your image..."):
     results = analyze_image(image)
    st.success("Analysis completed!")
    for _, label, probability in results:
        st.write(
            f"🔍 {label}: {probability * 100:.2f}%"
        )
