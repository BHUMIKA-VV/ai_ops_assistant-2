# AI Operations Assistant

A multi-agent AI Operations Assistant that accepts a natural language task, plans execution steps, calls real-world APIs, and returns a verified, structured response. The system runs fully locally and demonstrates agent-based reasoning, LLM usage, and real API integrations.

## 🚀 Features

- Multi-agent architecture (Planner, Executor, Verifier)
- LLM-powered reasoning with structured JSON outputs
- Integration with real third-party APIs
- Runs locally on localhost using a single command
- No hardcoded responses
- Pluggable LLM backend (local or cloud)

## 🧠 Architecture Overview

The system follows a three-agent pipeline:

### 1. Planner Agent
- Converts the user's natural-language task into a step-by-step JSON plan
- Decides which tools/APIs are required
- Uses an LLM to reason and output structured plans

### 2. Executor Agent
- Executes each step in the plan
- Calls real APIs via tool wrappers
- Collects raw execution results

### 3. Verifier Agent
- Validates whether the execution results fully satisfy the task
- Flags missing or incorrect data
- Returns a final structured response combining data + verification

## 🔌 Integrated APIs

This project integrates real third-party APIs:

- **GitHub REST API**
  - Searches repositories
  - Fetches repository metadata (stars, URLs, owners, descriptions)

- **OpenWeatherMap API**
  - Fetches current weather data by city

Additionally:
- Local LLM via Ollama (LLaMA model) for planning and verification
- (No billing or quota required)

## 📂 Project Structure
```
ai_ops_assistant/
├── agents/
│   ├── planner.py
│   ├── executor.py
│   └── verifier.py
├── tools/
│   ├── github_tool.py
│   └── weather_tool.py
├── llm/
│   └── ollama_client.py
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## ⚙️ Setup Instructions (Run Locally)

### 1️⃣ Clone the repository
```bash
git clone <your-repo-url>
cd ai_ops_assistant
```

### 2️⃣ Create and activate a virtual environment (recommended)

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Install and run Ollama (Local LLM)

Download Ollama:
👉 https://ollama.com/download

Pull a model:
```bash
ollama pull llama2
```

Verify:
```bash
ollama list
```

Ollama runs locally at:
```
http://localhost:11434
```

### 5️⃣ Configure environment variables

Create a `.env` file from the example:
```bash
cp .env.example .env
```

Fill in the required values.

## 🔐 Environment Variables (.env.example)
```bash
# GitHub API token (optional but recommended to avoid rate limits)
GITHUB_TOKEN=your_github_token_here

# OpenWeatherMap API key (required)
OPENWEATHER_API_KEY=your_openweather_api_key_here
```

⚠️ Never commit your `.env` file.

## ▶️ Running the Project (One Command)

Navigate to the project directory and start the application locally:
```bash
cd ai_ops_assistant
uvicorn main:app --reload
```

Alternatively, from the parent directory:
```bash
uvicorn ai_ops_assistant.main:app --reload
```

The API will be available at:
```
http://127.0.0.1:8000
```

Swagger UI:
```
http://127.0.0.1:8000/docs
```

## 🧪 Example Prompts to Test the System

Use these with `POST /execute`:

### Find repositories + weather
```
Find the top 2 Python AI GitHub repositories and the current weather in London
```

### Different city
```
Find popular Python machine learning repositories and the weather in New York
```

### DevOps focus
```
Get top GitHub repositories related to DevOps automation and the weather in Berlin
```

### AI tooling
```
Search for trending AI agent frameworks on GitHub and show the weather in San Francisco
```

### General query
```
Find Python data science repositories and today's weather in Tokyo
```

## 🏗️ Known Limitations / Tradeoffs

- LLM responses may not always produce perfect JSON; retries are handled in code.
- API rate limits apply (GitHub: 60/hour without token, OpenWeather: 1000/day free).
- Ollama must be running locally for LLM calls.
- No caching implemented yet (could be added for performance).
- Parallel execution not implemented (sequential for simplicity).
