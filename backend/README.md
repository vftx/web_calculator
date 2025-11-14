# Backend Setup

1. Create virtual environment (already in repo as `.venv` placeholder) or run `python3 -m venv backend/.venv`.
2. Activate it and install dependencies once pip/network are available:
   ```bash
   source backend/.venv/bin/activate
   pip install -r backend/requirements.txt
   ```
3. Run the app via `uvicorn backend.src.main:app --reload --port 8000`.

> Note: Automated installation was skipped because ensurepip/pip could not be bootstrapped in the offline environment.
