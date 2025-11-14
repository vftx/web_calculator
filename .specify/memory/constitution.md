<!--
Sync Impact Report
- Version change: 1.1.0 → 2.0.0
- Modified principles:
  - I. KISS Delivery → Backend: Python 3 + FastAPI
  - II. YAGNI Scope Control → Frontend: React + Vite
  - III. Python 3.x + FastAPI Standard → KISS + YAGNI Always
  - IV. Contract-Focused API Delivery → Typed & Documented Backend
  - V. Operational Simplicity → Single-Screen Calculator UX
- Added sections: Repository Structure Guidance, Testing Guidance
- Removed sections: Delivery Guardrails, Workflow Expectations
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
  - ⚠ .specify/templates/commands (directory absent; confirm if command templates are required)
- Follow-up TODOs: None
-->

# Advanced UV Constitution

## Core Principles

### I. Backend: Python 3 + FastAPI
All server logic MUST live in Python 3.11+ FastAPI apps located under `backend/src/`. Only add
dependencies that materially reduce work; otherwise rely on the standard library and Pydantic.
FastAPI routers expose every calculation and state transition so the backend stays transparent and
easy to test.

### II. Frontend: React + Vite
All UI MUST be implemented with React 18+ (functional components + hooks) bootstrapped via Vite
inside `frontend/`. No alternative frameworks or meta-builders are permitted without governance
approval and a rollback plan. Keep bundles tiny: a single calculator page plus supporting hooks.

### III. KISS + YAGNI Always
Every commit MUST defend why the work is the simplest viable option. Scope creep goes into a
backlog note, not the codebase. If a helper, component, or endpoint is not essential for the
calculator MVP, do not build it. Refactors are justified only when they delete code or make tests
clearer.

### IV. Typed & Documented Backend
Every FastAPI route, dependency, and helper MUST include Python type hints, docstrings explaining
inputs/outputs, and inline comments only where behavior is non-obvious. PRs without full typing or
docstrings cannot merge. This ensures future contributors can extend the calculator safely.

### V. Single-Screen Calculator UX
The UI MUST remain a single React screen focusing on the calculator experience. Additional pages,
modals, or navigation require explicit approval. Styling stays minimal (utility classes or light
CSS modules) to keep the UX distraction-free and maintainable.

## Repository Structure Guidance

- `backend/`
  - `src/app.py`: FastAPI app + router registration.
  - `src/api/`: Endpoint modules grouped by capability (e.g., arithmetic, history).
  - `src/services/`: Small pure functions reused by endpoints (documented + typed).
  - `tests/`: pytest suites (contract, unit). Keep fixtures in `tests/conftest.py`.
- `frontend/`
  - `src/main.tsx`: Vite bootstrap for the React tree.
  - `src/App.tsx`: Single calculator screen orchestrating hooks.
  - `src/components/`: Pure presentational components (buttons, display).
  - `src/hooks/`: Thin hooks for interacting with backend endpoints.
  - `src/tests/`: React Testing Library specs (only when required).
- Shared configuration: root `.editorconfig`, `pyproject.toml` for backend, `package.json` for
  frontend. Scripts must lint/type-check before running tests.

Codex MUST scaffold new work by updating these directories only; no parallel projects or nested
frameworks.

## Testing Guidance

1. **Backend first**: When tests are needed, start with pytest + `httpx.AsyncClient` to hit the
   FastAPI routes. Each new endpoint gets a failing contract test plus unit tests for helper
   functions.
2. **Frontend later**: Add React Testing Library specs only if behavior cannot be covered by
   backend contracts (e.g., input formatting). Tests live under `frontend/src/tests/` and render
   the single calculator screen.
3. **Types as safety net**: mypy (or pyright) runs on `backend/src/` to enforce typing discipline.
4. **Snapshots avoided**: Prefer explicit assertions so changes stay obvious.

## Governance

- **Authority**: This constitution is the single source of truth. Reviews block any deviation from
  the mandated stacks, structure, or simplicity principles.
- **Amendments**: Proposals require a short rationale, version bump reasoning, and a plan for
  updating scaffolding/templates before the change lands.
- **Versioning**: Semantic versioning governs this document. Major = principle rewrite/removal,
  Minor = new principle/section, Patch = wording clarifications.
- **Compliance reviews**: Before a PR merges, confirm directory usage matches the structure above,
  backend code is fully typed/documented, and the frontend remains a single calculator screen.

**Version**: 2.0.0 | **Ratified**: 2025-11-14 | **Last Amended**: 2025-11-14
