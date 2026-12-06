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
- No cloud AI API key required.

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
4. Internet connection for initial setup and model download.

## 📥 Step 1: Clone the Repository

```bash
git clone https://github.com/digishasavaliya/Local_AI_Model.git
```

Navigate into the project:

```bash
cd Local_AI_Model
```

## 🐍 Step 2: Setup Python Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🦙 Step 3: Download and Install Ollama

Ollama is a tool that allows you to download and run Large Language Models (LLMs) locally on your computer.

### Windows Installation

1. Open the official Ollama website:

   https://ollama.com/download

2. Select Windows.
3. Download the Ollama installer.
4. Run the downloaded installer.
5. Complete the installation.
6. Open a new CMD or PowerShell terminal.

Verify installation:

```bash
ollama --version
```

### macOS Installation

1. Visit https://ollama.com/download
2. Download the macOS version.
3. Install and open Ollama.
4. Open Terminal.

Verify:

```bash
ollama --version
```

### Linux Installation

Open your terminal and execute:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify:

```bash
ollama --version
```

## 🧠 Step 4: Download Qwen 2.5 Model

This project uses the Qwen 2.5 1.5B model.

Download it using:

```bash
ollama pull qwen2.5:1.5b
```

Wait until the model download is completed.

**Alternative:** You can download and start the model in a single command:

```bash
ollama run qwen2.5:1.5b
```

This model download happens only once per computer, unless the model is removed.

## 🔍 Step 5: Verify Ollama Model

Check whether the model is installed:

```bash
ollama list
```

Expected model name:

```text
qwen2.5:1.5b
```

Check model information:

```bash
ollama show qwen2.5:1.5b
```

## ▶️ Step 6: Run Ollama

Ollama normally runs as a background service after installation and starts automatically on Windows and macOS.

If Ollama is not running, start its server manually:

```bash
ollama serve
```

Keep this terminal open while using the model.

**Important:** If you get an address already in use error, Ollama is probably already running. You do not need to start another server.

Ollama uses this default local API address:

```text
http://localhost:11434
```

### Test Ollama

Open another terminal and run:

```bash
ollama run qwen2.5:1.5b
```

Ask a question:

```text
Hello, introduce yourself.
```

If the model responds, Ollama is working successfully!

To exit the chat:

```text
/bye
```

## 🔌 Step 7: Run the Project

Your project provides three ways to interact with the local AI model.

### Option 1: Terminal Chatbot

```bash
python chatbot.py
```

Ask questions directly in the terminal.

Type `exit` to stop the chatbot.

### Option 2: FastAPI Backend

Start the backend:

```bash
uvicorn main:app --reload --port 8000
```

Open API documentation:

http://127.0.0.1:8000/docs

Available endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/chat` | Send a question |
| POST | `/reset` | Clear conversation history |

### Option 3: Streamlit Web Application

First, start FastAPI in one terminal.

Open another terminal in the project directory.

Activate your virtual environment and run:

```bash
streamlit run app.py
```

Open the URL shown in the terminal, usually:

http://localhost:8501

Now you can chat with your local AI assistant through the web interface!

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

Default project configuration:

| Component | Configuration |
|---|---|
| LLM | Qwen 2.5 1.5B |
| Ollama API | http://localhost:11434 |
| FastAPI | http://localhost:8000 |
| Streamlit | http://localhost:8501 |

The Ollama model must be installed before starting the application.

## 🧯 Troubleshooting

### 1. Ollama command not recognized

Check that Ollama is installed and available in your system PATH. Restart your terminal after installation.

### 2. Model not found

Download the model:

```bash
ollama pull qwen2.5:1.5b
```

### 3. Connection refused

Make sure the Ollama server is running.

```bash
ollama serve
```

If it is already running, do not start another instance.

### 4. FastAPI connection error

Start the backend:

```bash
uvicorn main:app --reload --port 8000
```

### 5. Streamlit API error

Check that FastAPI is running on port 8000 and that the frontend is configured to use the correct backend URL.

### 6. Python module not found

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔒 Privacy

This application runs AI inference locally using Ollama.

Your prompts are processed through the local Ollama service instead of a cloud AI API.

No cloud AI API key is required for local model inference.

Do not expose the local API publicly without appropriate authentication and security protections.

## 👩‍💻 Author

**Digisha Savaliya**

GitHub: https://github.com/digishasavaliya

Project Repository:

https://github.com/digishasavaliya/Local_AI_Model

## ⭐ Support

If you find this project useful, please consider giving the repository a ⭐ on GitHub.

Contributions, suggestions, and improvements are welcome!

---

**Built with ❤️ using Python, Ollama, Qwen 2.5, FastAPI, and Streamlit.**