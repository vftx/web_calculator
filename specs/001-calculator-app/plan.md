# Implementation Plan: Classic Calculator App

**Branch**: `001-calculator-app` | **Date**: 2025-11-14 | **Spec**: [/specs/001-calculator-app/spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-calculator-app/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

We are building a tiny full-stack calculator where a React/Vite single screen sends arithmetic
requests to a FastAPI backend via `POST /calculate`. The backend validates inputs, handles division
by zero gracefully, and returns lightweight JSON responses while keeping the codebase minimal and
easy to run locally with one command per tier. CORS must allow `http://localhost:5173`, and both
layers emphasize readability over abstractions.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11 (FastAPI backend) + React 18 (Vite) frontend  
**Primary Dependencies**: FastAPI, Pydantic, Uvicorn, pytest/httpx, React, Vite, React Testing Library  
**Storage**: No persistent storage; all calculations computed in-memory per request  
**Testing**: pytest with httpx AsyncClient + mypy; React Testing Library for UI smoke tests  
**Target Platform**: Backend served via uvicorn on localhost:8000; frontend via Vite dev server on localhost:5173  
**Project Type**: Single FastAPI service + single-screen React SPA  
**Frontend Framework**: React 18 + Vite (mandatory per constitution)  
**Performance Goals**: Display each calculation result within 1 second round-trip on localhost  
**Constraints**: Enforce KISS/YAGNI, single calculator screen, typed backend with docstrings, HTTP 200 even for handled math errors  
**Scale/Scope**: 1 endpoint (`POST /calculate`), 1 React screen with ~3 components, concurrency limited to dev usage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Backend: Python 3 + FastAPI**: One router module `backend/src/api/calculate.py` hosts `POST /calculate`
  backed by small helper functions in `backend/src/services/operations.py`. All functions will be typed
  and documented with docstrings referencing valid operators.
- **Frontend: React + Vite**: Work is limited to `frontend/src/App.tsx`, `frontend/src/components/ResultDisplay.tsx`,
  and a custom hook `frontend/src/hooks/useCalculator.ts`. The entire UX remains a single screen rendered by
  `App.tsx`.
- **KISS + YAGNI**: Scope is restricted to binary operations with immediate rendering. Persistence, history,
  theming, or keyboard shortcuts are explicitly out of scope and documented as future ideas if needed.
- **Typed & Documented Backend**: Pydantic models in `backend/src/schemas.py` capture input/output typing.
  We run `mypy backend/src` in CI and require docstrings on public functions and routers describing purpose
  and error behavior.
- **Single-Screen Calculator UX**: No routing libraries or multi-page structures are introduced. All state
  stays within the calculator hook, ensuring compliance with the single-screen mandate.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
backend/
├── src/
│   ├── app.py
│   ├── api/
│   ├── services/
│   └── schemas.py
└── tests/

frontend/
├── src/
│   ├── main.tsx
│   ├── App.tsx
│   ├── components/
│   ├── hooks/
│   └── tests/
└── vite.config.ts

scripts/
├── dev-backend.sh
└── dev-frontend.sh
```

**Structure Decision**: Use the calculator layout above; both backend and frontend live in single projects
with tests co-located to keep the repo minimal and constitution-compliant.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

## Phase 0: Research

- **Research FastAPI validation for calculator inputs** → documented numeric limits and operator enums in `research.md`.
- **Research best practices for handled math errors** → chose HTTP 200 with `{result:null,message}` envelope.
- **Research CORS configuration for localhost** → limited to `http://localhost:5173` using FastAPI CORSMiddleware.
- **Research React single-screen state pattern** → selected `useCalculator` hook to encapsulate fetch + state.
- **Research local dev workflow** → opted for paired npm scripts (dev:backend/dev:frontend) to keep commands simple.

Outcome: all open questions resolved inside [`research.md`](./research.md); no NEEDS CLARIFICATION remain.

## Phase 1: Design & Contracts

- **Data model**: Defined `CalculationRequest` and `CalculationResponse` entities reflecting validation, error handling,
  and nullability (`data-model.md`).
- **API contract**: Authored OpenAPI snippet (`contracts/calculate.yaml`) for `POST /calculate`, including schemas and
  expected status codes.
- **Quickstart**: Added runnable instructions covering dependency install, backend/frontend commands, and validation
  steps (`quickstart.md`).
- **Agent context**: Updated Codex context via `.specify/scripts/bash/update-agent-context.sh codex`.

Post-design Constitution Check: All gates remain satisfied (single FastAPI router + single React screen, typed backend,
and no scope creep).

## Phase 2: Implementation Plan

### Backend (FastAPI in `/backend`)

1. **Scaffold project tree**
   - Create `/backend` with `src/` and `tests/` subfolders.
   - Inside `src/`, add `main.py` (FastAPI app + router include), `api/calculate.py` (router), `schemas.py`
     (Pydantic request/response models), and `services/operations.py` (pure math helpers).
   - Provide `requirements.txt` (FastAPI, uvicorn[standard], pydantic, pytest, httpx, mypy).
2. **Set up environment (WSL friendly)**
   - ```bash
     cd backend
     python3 -m venv .venv
     source .venv/bin/activate
     pip install -r requirements.txt
     ```
   - Note: In WSL ensure `python3` refers to Linux Python; install via `sudo apt install python3.11 python3.11-venv`
     if needed.
3. **Implement FastAPI app**
   - `main.py`: instantiate FastAPI, configure CORSMiddleware for `http://localhost:5173`, include router.
   - `schemas.py`: define `CalculationRequest` (fields `a`, `b`, `op`) and `CalculationResponse`.
   - `services/operations.py`: implement `add`, `subtract`, `multiply`, `divide` (return `float`, guard division-by-zero).
   - `api/calculate.py`: create router with `@router.post("/calculate")`, inject models, return JSON envelope
     with `result` or friendly message. Keep status code 200.
4. **Add tests**
   - `tests/contract/test_calculate.py`: use `httpx.AsyncClient` to hit FastAPI `app` fixture for +, -, *, / and division-by-zero cases.
   - Optional `tests/unit/test_operations.py` to cover service functions.
5. **Run backend**
   - Activate venv then: `uvicorn src.main:app --reload --port 8000`.
   - Provide helper script `npm run dev:backend` or shell script `/scripts/dev-backend.sh` invoking above command.

### Frontend (React + Vite in `/frontend`)

1. **Create Vite project**
   - From repo root under WSL:
     ```bash
     npm create vite@latest frontend -- --template react-ts
     cd frontend
     npm install
     ```
   - Ensure Node.js (>=18) installed inside WSL (e.g., via nvm).
2. **Implement calculator screen**
   - `src/App.tsx`: keep single component with two number inputs, operator `<select>`, “Calculate” button,
     and result/error display area.
   - Use React state to track `a`, `b`, `op`, and server response. Loading indicator optional but keep minimal.
   - On submit, call `fetch("http://localhost:8000/calculate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(...) })`.
   - Handle JSON result: if `result !== null`, show number (rounded per backend); otherwise display `message`.
3. **Styling/testing**
   - Keep styling simple (inline styles or minimal CSS). Add `src/tests/App.test.tsx` using React Testing Library to
     mock fetch and assert UI updates.
4. **Run frontend**
   - `npm run dev` (or script alias `npm run dev:frontend`) to start Vite on `http://localhost:5173`.

### Integration & Verification

1. **Start both tiers**
   - In separate WSL terminals:
     - Backend: `cd backend && source .venv/bin/activate && uvicorn src.main:app --reload --port 8000`
     - Frontend: `cd frontend && npm run dev`
2. **Manual test**
   - Visit `http://localhost:5173`, perform operations (+, -, *, /, divide by zero). Confirm network tab shows
     POST `http://localhost:8000/calculate`, responses show expected payload, and UI updates accordingly.
3. **Automated checks**
   - Backend: `cd backend && source .venv/bin/activate && pytest && mypy src`
   - Frontend: `cd frontend && npm run test` (optional for smoke test).
4. **Environment notes (WSL)**
   - All commands assume Linux paths; ensure Windows firewall allows WSL to bind to localhost ports 5173/8000.
   - If using Windows browser, access via `http://localhost:5173` (WSL port forwarding works by default).
