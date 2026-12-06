
import streamlit as st
import requests

st.set_page_config(
    page_title="Local AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 My Local AI Chatbot")
st.caption("Powered by Ollama + Qwen 2.5")

API_URL = "http://127.0.0.1:8000/chat"
RESET_URL = "http://127.0.0.1:8000/reset"

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
question = st.chat_input("Ask me anything...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=300
                )

                response.raise_for_status()

                answer = response.json()["answer"]

                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.RequestException as e:
                st.error(f"API Error: {e}")

# Reset conversation
if st.button("Clear Chat"):
    try:
        requests.post(RESET_URL, timeout=10).raise_for_status()
        st.session_state.messages = []
        st.rerun()
    except requests.RequestException as e:
        st.error(f"Reset Error: {e}")
