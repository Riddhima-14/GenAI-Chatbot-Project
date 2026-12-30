
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="ELIXA - AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# App heading
st.title("🤖 ELIXA: The AI Chatbot")
st.caption("Your friendly AI assistant")

st.divider()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API Key not found. Please check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Answer in simple language."
        }
    ]

# Display previous messages
for message in st.session_state.messages:
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask ELIXA anything...")

if user_input:

    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("ELIXA is thinking... 🤔"):

            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=st.session_state.messages
                )

                ai_response = response.choices[0].message.content

                st.markdown(ai_response)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_response
                })

            except Exception as e:
                st.error(f"Error: {e}")

# Sidebar
with st.sidebar:
    st.header("🤖 About ELIXA")
    st.write(
        "ELIXA is an AI chatbot designed to "
        "answer your questions in simple language."
    )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Answer in simple language."
            }
        ]
        st.rerun()

    st.caption("Powered by Groq AI")
