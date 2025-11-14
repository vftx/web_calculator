---

description: "Task list template for feature implementation"
---

# Tasks: Classic Calculator App

**Input**: Design documents from `/specs/001-calculator-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Contract tests for every FastAPI endpoint are REQUIRED per the constitution. Add unit/integration tests as needed for risk coverage.

**Frontend**: Any UI work must target React 18+ functional components/hooks under `frontend/src/`
and keep the single calculator screen. State containers require explicit tasks and justification if
they exceed simple local/context state.

**Backend**: All code lives in `backend/src/` and MUST include Python type hints + docstrings.
Every task touching backend files should list the module path and note the typing/doc updates.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Backend**: `backend/src/api/*.py`, `backend/src/services/*.py`, `backend/tests/`
- **Frontend**: `frontend/src/App.tsx`, `frontend/src/components/`, `frontend/src/hooks/`, `frontend/src/tests/`
- **Scripts/config**: root-level tooling (e.g., `pyproject.toml`, `package.json`)
- Paths shown below assume the calculator layout - adjust only if governance approves

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize repo layout and shared tooling.

- [ ] T001 Create project directories `backend/` and `frontend/` at repository root
- [ ] T002 Add project-specific ignore rules to `backend/.gitignore` (for `backend/.venv/`) and `frontend/.gitignore` (for `frontend/dist/`)
- [ ] T003 Create backend dependency file `backend/requirements.txt` with FastAPI, uvicorn[standard], pydantic, pytest, httpx, mypy
- [ ] T004 Initialize frontend metadata (`frontend/package.json`, `frontend/vite.config.ts`) with Vite defaults

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Install dependencies and ensure local run scripts exist.

- [ ] T005 Install backend virtual environment and dependencies (`backend/.venv/`, `backend/requirements.txt`)
- [ ] T006 Add backend run script `scripts/dev-backend.sh` invoking `uvicorn backend.src.main:app --reload --port 8000`
- [ ] T007 Initialize Vite React project files inside `frontend/` (`frontend/package.json`, `frontend/vite.config.ts`, `frontend/src/App.tsx`)
- [ ] T008 Install frontend dependencies and generate lockfile `frontend/package-lock.json`
- [ ] T009 Add frontend run script `scripts/dev-frontend.sh` running `npm run dev --prefix frontend`

---

## Phase 3: User Story 1 - Calculate basic operations (Priority: P1) 🎯 MVP

**Goal**: Users can submit numbers and see backend-calculated results.

**Independent Test**: Enter 12 and 4 with each operator and verify UI matches backend responses.

### Tests for User Story 1 (CONTRACT TESTS REQUIRED) ⚠️

- [ ] T010 [P] [US1] Create backend contract tests for `/calculate` success cases in `backend/tests/contract/test_calculate.py`
- [ ] T011 [P] [US1] Add unit tests for arithmetic helpers in `backend/tests/unit/test_operations.py`

### Implementation for User Story 1

- [ ] T012 [US1] Implement FastAPI app entrypoint `backend/src/main.py` with app factory and router include
- [ ] T013 [US1] Create Pydantic models in `backend/src/schemas.py` for `CalculationRequest` and `CalculationResponse`
- [ ] T014 [US1] Implement arithmetic helpers in `backend/src/services/operations.py` with type hints and docstrings
- [ ] T015 [US1] Implement `/calculate` endpoint in `backend/src/api/calculate.py` returning JSON with result
- [ ] T016 [US1] Configure CORS middleware in `backend/src/main.py` to allow `http://localhost:5173`
- [ ] T017 [P] [US1] Create React component skeleton in `frontend/src/App.tsx` with form inputs and result area
- [ ] T018 [P] [US1] Add calculator hook in `frontend/src/hooks/useCalculator.ts` to manage form state and fetch calls
- [ ] T019 [US1] Wire submit handler in `frontend/src/App.tsx` to call backend via `fetch('http://localhost:8000/calculate')`
- [ ] T020 [US1] Display backend `result` or error message in `frontend/src/components/ResultDisplay.tsx`
- [ ] T021 [US1] Update `frontend/src/main.tsx` to render App component and basic styles

**Checkpoint**: UI shows results for +, -, *, / within 1 second using live backend.

---

## Phase 4: User Story 2 - Handle invalid operations (Priority: P2)

**Goal**: Prevent crashes for invalid inputs and division by zero, surfacing clear messages.

**Independent Test**: Submit 7 ÷ 0 and confirm inline message without UI crash.

### Tests for User Story 2 (CONTRACT TESTS REQUIRED) ⚠️

- [ ] T022 [P] [US2] Extend contract tests with division-by-zero case in `backend/tests/contract/test_calculate.py`
- [ ] T023 [P] [US2] Add frontend test mocking fetch errors in `frontend/src/tests/App.test.tsx`

### Implementation for User Story 2

- [ ] T024 [US2] Update `backend/src/api/calculate.py` to return `{result:null, message}` envelope for divide-by-zero
- [ ] T025 [US2] Add validation in `backend/src/schemas.py` to reject unsupported operators/NaN inputs
- [ ] T026 [US2] Add client-side validation in `frontend/src/App.tsx` to block unsupported operators before fetch
- [ ] T027 [US2] Surface backend error `message` styling in `frontend/src/components/ResultDisplay.tsx`

**Checkpoint**: Division by zero shows friendly message; invalid inputs are blocked gracefully.

---

## Phase 5: User Story 3 - Run locally with simple commands (Priority: P3)

**Goal**: Document one-command run instructions for backend and frontend.

**Independent Test**: Follow documented steps to start both tiers and perform a calculation end-to-end.

### Implementation for User Story 3

- [ ] T028 [US3] Document backend setup/run steps in `README.md` (venv, uvicorn command)
- [ ] T029 [US3] Document frontend setup/run steps in `README.md` (npm install, npm run dev)
- [ ] T030 [US3] Document manual calculator testing steps in `README.md` (`./README.md`) including enter values & expected results

**Checkpoint**: README instructions allow new dev to run both services with two commands.

---

## Phase N: Polish & Cross-Cutting Concerns

- [ ] T031 Update `specs/001-calculator-app/quickstart.md` with final command names and scripts
- [ ] T032 [P] Add lint/test scripts to `frontend/package.json` (npm run lint/test) and a helper target in `backend/Makefile` for mypy+pytest

---

## Dependencies & Execution Order

- Setup (Phase 1) → Foundational (Phase 2) → User Story 1 → User Story 2 → User Story 3 → Polish. Later phases depend on all previous ones.

## Parallel Example: User Story 1

- Run backend helper implementation (T014) in parallel with frontend component scaffolding (T017) once schemas exist.
- Contract tests (T010) and unit tests (T011) can be written concurrently with API implementation.

## Implementation Strategy

1. Complete Setup + Foundational to establish repo and dependencies.
2. Deliver MVP (User Story 1) fully before tackling error handling (User Story 2).
3. Add operational polish (User Story 3) and cross-cutting cleanup.
