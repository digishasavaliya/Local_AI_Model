
import ollama

print("===== LOCAL AI CHATBOT =====")
print("Type 'exit' to stop chatting.\n")

# Store conversation history
messages = []

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("AI: Goodbye!")
        break

    # Add user question to history
    messages.append({
        "role": "user",
        "content": question
    })

    # Send conversation to Ollama
    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=messages
    )

    # Get AI response
    answer = response["message"]["content"]

    print("\nAI:", answer)

    # Store AI response
    messages.append({
        "role": "assistant",
        "content": answer
    })
