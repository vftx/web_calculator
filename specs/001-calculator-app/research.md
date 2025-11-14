# Research Findings

## Input validation & limits
- **Decision**: Accept Python `float` inputs within ±1e9 for both operands and enforce operator enumeration via Pydantic models.
- **Rationale**: Fits calculator expectations, prevents overflow surprises, and keeps validation centralized in FastAPI schemas.
- **Alternatives considered**: Allow unbounded floats (risk of Infinity/NaN responses); use Decimal for exact math (adds complexity without requirements).

## Division-by-zero behavior
- **Decision**: Return HTTP 200 with `{ "result": null, "message": "Cannot divide by zero" }` so the frontend can render inline feedback without error handling branches.
- **Rationale**: MVP favors simplicity; keeping 200 avoids extra UI states and aligns with spec guidance.
- **Alternatives considered**: Return HTTP 400 (would complicate UI error handling); use Infinity as result (confusing for end users).

## CORS configuration
- **Decision**: Enable FastAPI CORSMiddleware for origin `http://localhost:5173`, allowing POST and standard headers.
- **Rationale**: Satisfies requirement for the Vite dev server while keeping surface limited to a single trusted origin.
- **Alternatives considered**: Allow all origins (less secure); proxy through Vite dev server (adds build complexity).

## Frontend data flow
- **Decision**: Implement a `useCalculator` hook that wraps fetch calls, handles loading/error state, and stores last result for display.
- **Rationale**: Keeps `App.tsx` clean, centralizes fetch logic, and matches single-screen constraint.
- **Alternatives considered**: Lift state into context (overkill for single component); call fetch directly inside components (harder to test).

## Local development workflow
- **Decision**: Provide two package scripts: `npm run dev:backend` (invokes uvicorn) and `npm run dev:frontend` (runs Vite), plus instructions for running both concurrently.
- **Rationale**: Keeps onboarding straightforward and meets non-functional requirement about simple commands.
- **Alternatives considered**: Use docker-compose (heavyweight for MVP); rely on make only (less accessible on Windows).
