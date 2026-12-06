
from fastapi import FastAPI
from pydantic import BaseModel
import ollama

app = FastAPI(title="Local AI Chatbot")

# Store conversation history
chat_history = []

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {
        "message": "Welcome to Local AI Chatbot!"
    }

@app.post("/chat")
def chat(request: ChatRequest):

    # Add user question
    chat_history.append({
        "role": "user",
        "content": request.question
    })

    # Send complete history to Ollama
    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=chat_history
    )

    answer = response["message"]["content"]

    # Save AI response
    chat_history.append({
        "role": "assistant",
        "content": answer
    })

    return {
        "question": request.question,
        "answer": answer
    }

@app.post("/reset")
def reset_chat():
    chat_history.clear()

    return {
        "message": "Chat history cleared!"
    }
