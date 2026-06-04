# 🔮 AURA — Autonomous Unified Remediation Agent

> An AI-powered log analysis and remediation system that uses a local LLM (Ollama) to detect errors, identify root causes, assess severity, and suggest safe fixes — all in real time.

---

## 📌 Overview

**AURA** monitors your application logs, feeds them to a locally running LLM (`phi3:mini` via Ollama), and returns structured insights including:

- 🔴 **Error Type** — What kind of error occurred
- 🧠 **Root Cause** — Why it happened
- ⚠️ **Severity** — How critical the issue is
- 🔧 **Fix** — Recommended remediation steps
- 💻 **Safe Command** — An auto-generated safe command to apply the fix

No data leaves your machine — everything runs locally.

---

## 🏗️ Project Structure

```
AURA/
├── backend/                 # FastAPI Python backend
│   ├── agents/              # AI agent logic
│   ├── api/                 # API routes
│   ├── core/                # Core config & utilities
│   ├── db/                  # Database models & connections
│   ├── llm/                 # LLM integration (Ollama)
│   ├── logs/                # Log collector & watcher
│   ├── models/              # Data models
│   ├── remediation/         # Remediation engine
│   ├── schemas/             # Pydantic schemas
│   ├── services/            # Business logic services
│   ├── utils/               # Helper utilities
│   ├── websocket/           # WebSocket support
│   ├── main.py              # App entry point
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variable template
│
├── frontend/                # React frontend
│   ├── src/                 # React source code
│   ├── public/              # Static assets
│   ├── package.json         # Node dependencies
│   └── .env.example         # Environment variable template
│
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

| Tool | Version |
|------|---------|
| Python | 3.10+ |
| Node.js | 18+ |
| PostgreSQL | 14+ |
| [Ollama](https://ollama.com) | Latest |

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AURA.git
cd AURA
```

---

### 2. Backend Setup

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
copy .env.example .env       # Windows
# cp .env.example .env       # macOS/Linux
# Then edit .env with your credentials
```

#### Configure `.env`

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/aura_db
SECRET_KEY=your_secret_key_here
```

#### Start the Backend

```bash
uvicorn main:app --reload --port 8000
```

Backend will be available at: **http://localhost:8000**  
API docs at: **http://localhost:8000/docs**

---

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Set up environment variables
copy .env.example .env       # Windows
# cp .env.example .env       # macOS/Linux

# Start the dev server
npm start
```

Frontend will be available at: **http://localhost:3000**

---

### 4. Ollama Setup (Local LLM)

AURA uses **Ollama** to run the LLM locally. Install it from [ollama.com](https://ollama.com), then pull the required model:

```bash
ollama pull phi3:mini
```

Make sure Ollama is running before starting the backend:

```bash
ollama serve
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `GET` | `/analyze` | Analyze logs using LLM |

---

## 🧠 How It Works

```
Application Logs
      │
      ▼
 Log Collector  ──►  LLM Analyzer (Ollama / phi3:mini)
      │                        │
      │                        ▼
      │              Structured JSON Response
      │              { error_type, root_cause,
      │                severity, fix, safe_command }
      │                        │
      └──────────────────────► API Response ──► Frontend UI
```

1. **Log Collection** — `logs/collector.py` reads log files from disk
2. **LLM Analysis** — `llm/analyzer.py` sends logs to Ollama with a structured prompt
3. **API Layer** — FastAPI exposes the analysis via REST endpoints
4. **Frontend** — React UI displays the results in real time

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** — High-performance Python web framework
- **Uvicorn** — ASGI server
- **Ollama** — Local LLM runtime
- **phi3:mini** — Microsoft's lightweight local LLM
- **PostgreSQL** — Database
- **SQLAlchemy** — ORM

### Frontend
- **React 19** — UI framework
- **JavaScript (ES6+)**

---

## 🔒 Environment Variables

### Backend (`backend/.env`)

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/aura_db` |
| `SECRET_KEY` | App secret key | `your_secret_key` |

### Frontend (`frontend/.env`)

| Variable | Description | Example |
|----------|-------------|---------|
| `REACT_APP_API_URL` | Backend API base URL | `http://localhost:8000` |
| `REACT_APP_WS_URL` | WebSocket URL | `ws://localhost:8000` |

> ⚠️ **Never commit `.env` files.** Always use `.env.example` as the template.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">
  Built with ❤️ — AURA, your intelligent remediation agent.
</div>
