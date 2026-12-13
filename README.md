# AutoCare AI (Phase 1)

Basic FastAPI backend with MongoDB Atlas connectivity for AutoCare AI.

## Setup

1. Create and activate the virtual environment (Windows PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Configure environment variables in `.env` (see `.env.example`):

```env
MONGODB_URL=your_mongodb_atlas_connection_string
DATABASE_NAME=autocare_ai
```

## Run the Server

```powershell
.\venv\Scripts\uvicorn.exe app.main:app --host 127.0.0.1 --port 8000
```

## Endpoints

- `GET /` — Service status message
- `GET /health` — MongoDB Atlas connectivity check
- `GET /docs` — Swagger UI documentation
