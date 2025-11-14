# Quickstart

## Prerequisites
- Python 3.12 with `python3-venv` + `pip`
- Node.js 18+ (WSL-compatible)

## Install dependencies
```bash
# Backend
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install
```

## Run backend
```bash
./scripts/dev-backend.sh
```

## Run frontend
```bash
./scripts/dev-frontend.sh
```

## Test end-to-end
1. Visit http://localhost:5173.
2. Enter values for `a`, `b`, and select an operator, then press **Calculate**.
3. Confirm the result or inline error message matches expectations while backend logs show `/calculate` traffic.
