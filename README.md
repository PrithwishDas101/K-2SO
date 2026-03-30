````md
# K-2SO Chatbot

A command-line AI chatbot inspired by K-2SO from Star Wars. It runs locally using Ollama and provides sarcastic, witty, and helpful responses with conversational memory.

---

## Features

- Local AI (no API key required)
- Conversation memory
- K-2SO-inspired personality (sarcastic, dry, and witty)
- Command-line interface
- Works offline after initial setup

---

## Requirements

- Python 3.x
- Ollama installed (https://ollama.com)

---

## Setup and Usage

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/k2so-bot.git
cd k2so-bot
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install and run Ollama

Download and install Ollama from:
[https://ollama.com](https://ollama.com)

Then run the model:

```bash
ollama run llama3
```

Keep this running in one terminal.

### 4. Run the chatbot

Open a new terminal and run:

```bash
python main.py
```

---

## Commands

* `/help` — Show available commands
* `/clear` — Reset conversation memory
* `exit` — Exit the chatbot

---

## Example

```
You: hi  
K-2SO: Finally, someone to talk to. I was starting to think it was just me and those dull droids out here.
```

---

## Tech Stack

* Python
* Requests
* Ollama (LLaMA 3)exit