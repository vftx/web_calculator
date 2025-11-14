# Quickstart

## Prerequisites
- Python 3.11+
- Node.js 18+

## Install dependencies
```bash
python -m venv .venv && source .venv/bin/activate
pip install fastapi uvicorn[standard] pydantic pytest httpx
cd frontend && npm install && cd ..
```

## Run backend
```bash
source .venv/bin/activate
uvicorn backend.src.app:app --reload --port 8000
```

## Run frontend
```bash
cd frontend
npm run dev
```

## Test end-to-end
1. Visit http://localhost:5173.
2. Enter values for `a`, `b`, and select an operator.
3. Submit and confirm the displayed result matches backend logs.
