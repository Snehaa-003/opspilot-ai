# OpsPilot AI — Backend

Modular FastAPI backend for **OpsPilot AI**, an Agentic AI-powered business operations and invoice intelligence platform.

## Project Structure

```text
backend/
  app/
    __init__.py
    main.py            # FastAPI app factory, CORS middleware, root endpoint
    config.py          # Environment-based configuration via python-dotenv
    api/
      __init__.py
      routes/
        __init__.py    # Aggregates v1 API routers
        health.py      # /api/v1/health endpoint
        invoices.py    # /api/v1/invoices endpoints
    schemas/
      __init__.py
      common.py        # Shared Pydantic response schemas
    services/
      __init__.py      # Business logic services (upcoming milestones)
  tests/
    test_health.py     # Automated API endpoint tests
  requirements.txt
  .env.example
  .gitignore
  README.md
```

## Setup on Windows 11

Open PowerShell inside the `backend` directory:

```powershell
cd C:\Users\user\opspilot-ai\backend
```

### 1. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution for the current session, allow it temporarily:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Configure Environment Variables (Optional)

Copy `.env.example` to `.env` and adjust values if needed:

```powershell
Copy-Item .env.example .env
```

## Running the Server

From `backend/` with the virtual environment activated:

```powershell
uvicorn app.main:app --reload
```

Or without activating the shell profile:

```powershell
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## Swagger / API Documentation

Once the server is running, open:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc
- **OpenAPI JSON:** http://127.0.0.1:8000/openapi.json

## Running Tests

From `backend/` with the virtual environment activated:

```powershell
pytest -v
```

Or explicitly via the virtual environment Python:

```powershell
.\venv\Scripts\python.exe -m pytest -v
```
