# Groq Terminal Chatbot

A simple command-line chatbot that streams responses in real time using
Groq's fast LLM inference API (Llama 3.1 8B Instant).

## Features

- Streaming responses (tokens print as they're generated, like ChatGPT)
- API key loaded securely from environment variables (never hardcoded)
- Type `quit` or `exit` to end the conversation

## Project Structure

```
week-1-ai-chat-assistant/
├── chatbot.py           # Main chatbot source code
├── requirements.txt     # Python dependencies
├── .env.example          # Sample environment variable config
├── .env                  # Your actual API key (create this yourself, not committed)
├── .gitignore             # Files/folders excluded from git
└── README.md              # This file
```

## Setup Instructions

### 1. Clone the repository
```powershell
git clone https://github.com/pratham-kamble/Week-1-Ai-Chat-Assistant
cd Week-1-Ai-Chat-Assistant
```

### 2. Create and activate a virtual environment
```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```powershell
pip install -r requirements.txt
```

### 4. Configure your API key
Copy the example env file:
```powershell
copy .env.example .env
```
Open `.env` and paste your real key from https://console.groq.com/keys:
```
GROQ_API_KEY=your_actual_key_here
```

### 5. Run the chatbot
```powershell
python chatbot.py
```

## Usage

```
Chatbot (Groq): type 'quit' or 'exit' to stop

you : What is a transformer model?
Chatbot: A transformer is a neural network architecture...

you : quit
Chatbot: Goodbye!
```

## Tech Stack

- **Python 3.10+**
- **Groq API** — fast LLM inference (Llama 3.1 8B Instant)
- **python-dotenv** — secure environment variable management



