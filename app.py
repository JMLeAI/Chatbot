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


Question = st.chat_input("Ask your question...")

if Question:

    st.session_state.messages.append({
        "role": "user",
        "content": Question
    })

    with st.chat_message("user"):
        st.write(Question)

    intention = detect_intentions(Question)

    answer = get_answer(intention)

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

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
