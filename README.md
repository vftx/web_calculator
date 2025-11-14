# Classic Calculator App

Full-stack calculator built with FastAPI (Python 3.12) and React + Vite. This README explains how to run both tiers locally under WSL or any Unix-like environment.

## Backend (FastAPI)

1. **Create virtual environment**
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the API**
   ```bash
   uvicorn backend.src.main:app --reload --port 8000
   ```
4. Use `scripts/dev-backend.sh` from the repo root to simplify the command: `./scripts/dev-backend.sh`.

> If pip/ensurepip is unavailable in your WSL image, install `python3-venv` and `python3-pip` (e.g., `sudo apt install python3-venv python3-pip`) before running the commands above.

## Frontend (React + Vite)

1. Install Node.js 18+ inside WSL.
2. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```
3. Start the dev server:
   ```bash
   npm run dev
   ```
4. Or run `./scripts/dev-frontend.sh` from repo root to start Vite with default settings.

The frontend expects the backend to run at `http://localhost:8000` with CORS enabled for `http://localhost:5173`.

## Manual Testing Checklist

1. Open `http://localhost:5173` in your browser.
2. Enter values for **A** and **B**, choose an operator, and click **Calculate**.
3. Confirm:
   - Valid operations display the numeric result within one second.
   - Division by zero returns the message "Cannot divide by zero" with no crash.
   - Network failures display "Unable to reach calculator service".
4. Watch backend logs to verify requests hit `/calculate` with the expected payload.

## Additional Notes

- Specs and tasks live under `specs/001-calculator-app/` for reference.
- Contract tests for `/calculate` are located in `backend/tests/contract/test_calculate.py`.
- Frontend tests live in `frontend/src/tests/` and use Vitest.
