# Feature Specification: Classic Calculator App

**Feature Branch**: `001-calculator-app`  
**Created**: 2025-11-14  
**Status**: Draft  
**Input**: User description: "I want to build a classic calculator as a small full-stack app. Requirements:
- Backend: Python + FastAPI.
- Frontend: React (using Vite).
- The app is a simple calculator that:
  - Takes two numbers (a, b) and an operator (+, -, *, /).
  - Displays the result returned by the backend.
- The backend should expose:
  - POST /calculate that accepts JSON: { \"a\": number, \"b\": number, \"op\": \"+|-|*|/\" }.
  - Returns JSON: { \"result\": number }.
  - Handle division by zero gracefully (for now return some special value or message).
- Non-functional:
  - CORS configured so that a React frontend at http://localhost:5173 can call the API.
  - Code should be small and easy to read.
  - Ready to be run locally with simple commands."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Calculate basic operations (Priority: P1)

A user opens the calculator, inputs two numbers along with +, -, *, or /, submits the form, and immediately sees the computed result.

**Why this priority**: Core promise of the calculator; without it the product has no value.

**Independent Test**: Enter 12 and 4 with each supported operator and verify the displayed value equals the backend response.

**Acceptance Scenarios**:

1. **Given** the calculator screen is loaded, **When** the user provides numeric values, selects `+`, and submits, **Then** the UI shows the backend-supplied sum within one second.
2. **Given** valid inputs and operator `*`, **When** the user submits, **Then** the result reflects multiplication and the previous result is replaced.

---

### User Story 2 - Handle invalid operations (Priority: P2)

A user accidentally divides by zero or submits malformed values and needs a readable message instead of a crash.

**Why this priority**: Prevents confusing failures and enforces safe math behavior.

**Independent Test**: Submit 7 ÷ 0 and verify the UI shows the configured error message while keeping the form usable.

**Acceptance Scenarios**:

1. **Given** inputs 7 and 0 with `/`, **When** the calculation runs, **Then** the backend returns a structured error that the UI displays inline.
2. **Given** an unsupported operator, **When** the user submits, **Then** the UI warns the user without hitting the backend (form validation) and prevents the request.

---

### User Story 3 - Run locally with simple commands (Priority: P3)

As a developer, I can start backend and frontend locally with single commands and watch requests flow end-to-end so I can demo quickly.

**Why this priority**: Operational smoothness ensures contributors can verify features without setup friction.

**Independent Test**: Follow the README quickstart, run backend and frontend, perform a calculation from the browser, and verify logs show the processed request.

**Acceptance Scenarios**:

1. **Given** a clean environment, **When** the developer runs the documented backend command, **Then** the API starts with CORS enabled for `http://localhost:5173`.
2. **Given** the frontend command runs successfully, **When** a calculation is submitted, **Then** network logs confirm the POST request and response without manual configuration changes.

---

> **FastAPI Alignment**: Each story must map to a single FastAPI endpoint or background task
> that can be deployed, tested, and rolled back independently. If additional endpoints are
> required, document why KISS/YAGNI cannot be satisfied otherwise.
>
> **React Alignment**: UI-oriented stories must identify the single calculator page/component
> impacted and the minimal state/hooks they rely on. Non-React approaches or additional screens
> require explicit approval notes.

### Edge Cases

- Division by zero should return a result payload with `result: null` and `message: "Cannot divide by zero"` while keeping HTTP 200 to simplify UI handling.
- Non-numeric input (NaN, empty strings) must be blocked on the frontend and validated by the backend with a structured error response.
- Backend or network failure displays a friendly fallback (e.g., "Service unavailable, try again") without clearing previous successful result.
- Floating-point precision: Show results rounded to 6 decimal places to avoid surprising long decimals.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The UI MUST allow entry of two numbers and selection of +, -, *, or /, defaulting to addition.
- **FR-002**: Submitting the form MUST issue a POST request to `/calculate` and show the `result` field from the response within one second.
- **FR-003**: The backend MUST validate inputs (numbers within ±1e9 and allowed operators) and reject invalid payloads with a descriptive error body.
- **FR-004**: Division by zero MUST return `{ "result": null, "message": "Cannot divide by zero" }` while leaving HTTP status 200 so the UI can render the message inline.
- **FR-005**: CORS MUST allow `http://localhost:5173` origins with POST requests and JSON headers.
- **FR-006**: Project MUST include documented commands (e.g., `make dev` or npm scripts) that start backend and frontend concurrently with sensible defaults.
- **FR-007**: Backend responses MUST be type-hinted and documented so autogenerated docs (e.g., OpenAPI) remain accurate.

### Key Entities *(include if feature involves data)*

- **CalculationRequest**: Represents a single arithmetic operation with attributes `a: number`, `b: number`, `op: string (+|-|*|/)`.
- **CalculationResponse**: Includes `result: number | null`, optional `message: string` for error context, and echoes the operator to aid debugging.

### API Contract (FastAPI)

Document every endpoint or background task added by this feature.

| Endpoint     | Method | Request Model        | Response Model        | Notes                          |
|--------------|--------|----------------------|-----------------------|--------------------------------|
| `/calculate` | POST   | `CalculationRequest` | `CalculationResponse` | Success 200 on valid requests |

For each entry include:
- Expected status codes: 200 for success or handled math errors; 400 only for malformed JSON.
- Validation: numeric range checks, operator enumeration, division-by-zero guard.
- Contract tests: `backend/tests/contract/test_calculate.py::test_basic_ops` and `::test_division_by_zero` fail before implementation.

### Backend Typing & Documentation

- `backend/src/api/calculate.py`: FastAPI router with fully typed request/response models and docstrings referencing supported operators.
- `backend/src/services/operations.py`: Pure functions for each arithmetic action returning `float`; document rounding behavior.
- Pydantic models live in `backend/src/schemas.py` and describe constraints (regex for operator, numeric bounds).
- Tooling: `mypy backend/src`, `pytest backend/tests`, and `uvicorn backend.src.app:app --reload` documented in README.

### React Components *(if applicable)*

- **Component**: `CalculatorScreen` — wraps the entire layout (inputs, operator selector, result display) and stays as the single page.
- **Component**: `ResultDisplay` — reads the latest response, shows numbers or the division-by-zero message without additional navigation.
- **State**: `useCalculator` hook — stores `a`, `b`, `op`, `result`, `message`, and handles fetch calls to `/calculate`.
- **Screen impact**: All elements remain on the same page; no routing or modal layers introduced.

Clarify testing approach (e.g., React Testing Library) and how the UI maps to the API contract above.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 95% of calculations (valid inputs) return and display results within 1 second of submission on localhost.
- **SC-002**: 100% of division-by-zero attempts show the friendly message without crashing or clearing the form.
- **SC-003**: Developers can follow README instructions and run both tiers using two or fewer terminal commands.
- **SC-004**: Error responses include actionable text so that fewer than 5% of invalid submissions lead to ambiguous UI states during manual testing.

## Assumptions

- Calculations operate on standard double-precision floating point numbers; no big number support is required.
- Only synchronous interactions are needed; no operation history or persistence is in scope for this MVP.
- Returning HTTP 200 for handled math errors is acceptable because the frontend logic is simplified.
