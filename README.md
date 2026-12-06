# 🤖 Local AI Model | Private AI Chatbot

A lightweight local AI chatbot powered by **Ollama, Qwen 2.5, FastAPI, and Streamlit**.

Run your own AI chatbot locally on your computer without depending on cloud-based AI APIs.

## 🚀 Features

- Local AI inference using Ollama.
- Qwen 2.5 (1.5B) language model.
- Interactive chatbot using Streamlit.
- REST API backend using FastAPI.
- Terminal-based chatbot.
- Conversation history support.
- Clear chat functionality.
- No API key required.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Ollama | Run local AI models |
| Qwen 2.5 1.5B | Large Language Model |
| FastAPI | Backend API |
| Streamlit | Chatbot frontend |
| Requests | HTTP communication |

## 📁 Project Structure

```text
Local_AI_Model/
│
├── app.py              # Streamlit frontend
├── main.py             # FastAPI backend
├── chatbot.py          # Terminal chatbot
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── .gitignore          # Ignored files
```

## 📋 Prerequisites

Before starting, install:

1. Python 3.10 or newer.
2. Git.
3. Ollama.
4. An internet connection for initial setup and model download.

Download:

- Python: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads
- Ollama: https://ollama.com/download

## 📥 Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/digishasavaliya/Local_AI_Model.git
```

### Step 2: Navigate to the project

```bash
cd Local_AI_Model
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 5: Install Python dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Download the Ollama model

Make sure Ollama is installed and running.

```bash
ollama pull qwen2.5:1.5b
```

Verify the model:

```bash
ollama list
```

## ▶️ Run the Application

Choose any one of the following methods.

### Option 1: Terminal Chatbot

```bash
python chatbot.py
```

Type your questions in the terminal.

Type `exit` to stop the chatbot.

### Option 2: FastAPI Backend

Start the backend:

```bash
uvicorn main:app --reload --port 8000
```

Open the API documentation:

http://127.0.0.1:8000/docs

Available endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/chat` | Send a question |
| POST | `/reset` | Clear conversation history |

### Option 3: Streamlit Web Chatbot

First, start the FastAPI backend in one terminal.

Then open another terminal and run:

```bash
streamlit run app.py
```

Open the URL displayed in your terminal, usually:

http://localhost:8501

Start chatting with your local AI assistant!

## 🏗️ System Architecture

```text
             User
               |
       Streamlit / Terminal
               |
           FastAPI
               |
            Ollama
               |
          Qwen 2.5
               |
         AI Response
               |
             User
```

## ⚙️ Configuration

The current project uses:

- Model: `qwen2.5:1.5b`
- FastAPI port: `8000`
- Streamlit port: `8501`
- Ollama default API: `11434`

The model must be available in Ollama before starting the chatbot.

## 🧯 Troubleshooting

**1. Model not found**

Run:

```bash
ollama pull qwen2.5:1.5b
```

**2. Connection refused**

Make sure Ollama and the FastAPI backend are running.

**3. Streamlit API error**

Check that FastAPI is running on port 8000.

**4. Module not found**

Activate your virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

## 🔒 Privacy

The application runs its AI inference locally through Ollama. Your questions are sent to your local Ollama service rather than a cloud AI API.

Do not expose the development API publicly without adding appropriate authentication and security protections.

## 👩‍💻 Author

**Digisha Savaliya**

GitHub: https://github.com/digishasavaliya

Project: https://github.com/digishasavaliya/Local_AI_Model

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

Contributions, suggestions, and improvements are welcome!

---

**Built with Python, Ollama, Qwen 2.5, FastAPI, and Streamlit.**