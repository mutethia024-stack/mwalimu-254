# AI Tutor Starter Repo (Kenya curriculum)

Minimal starter scaffold: FastAPI backend (SQLite) and a static web frontend.

Quick start (Python 3.10+):

Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
# seed sample data
python -m app.seed
# run server
uvicorn app.main:app --reload --port 8000
```

Frontend

Open `frontend/index.html` in a browser, or serve it with a static server:

```bash
cd frontend
python -m http.server 3000
# then open http://localhost:3000
```

API endpoints

- `GET /health` - health check
- `POST /seed` - seed sample data (also available via `python -m app.seed`)
- `GET /lessons` - list lessons
- `GET /lessons/{id}` - get a lesson
- `POST /chat` - mock AI chat (stubbed for now)

Next steps

- Replace the `POST /chat` stub with a RAG + LLM implementation
- Add authentication, payments, and mobile client (React Native or Flutter)
