# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11+ (FastAPI backend) + React 18 (Vite) frontend  
**Primary Dependencies**: FastAPI, Pydantic, httpx, React, Vite (list extras + justification)  
**Storage**: [default to in-memory/file unless persistence justified]  
**Testing**: pytest + httpx AsyncClient; React Testing Library (only when necessary)  
**Target Platform**: Backend via uvicorn; frontend via Vite dev server/build  
**Project Type**: Single FastAPI service + single-screen React SPA  
**Frontend Framework**: React 18 + Vite (mandatory; document if backend-only change)  
**Performance Goals**: [e.g., <50ms per calculation or NEEDS CLARIFICATION]  
**Constraints**: Enforce KISS/YAGNI, single calculator screen, typed backend  
**Scale/Scope**: [# endpoints, components, calculations supported]

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Backend: Python 3 + FastAPI**: Identify the router module(s) inside `backend/src/api/` and the
  helper services touched. Confirm type hints + docstrings will be added/updated.
- **Frontend: React + Vite**: Describe the React components/hooks inside `frontend/src/` that will
  change while preserving the single calculator screen.
- **KISS + YAGNI**: Document the minimum viable scope, noting any deferred/stretch ideas separately.
- **Typed & Documented Backend**: Explain how new code will satisfy typing + documentation
  requirements (mypy configuration, docstring format, etc.).
- **Single-Screen Calculator UX**: Confirm no new pages/routes are introduced; explain why any UI
  addition still fits within the calculator layout.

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
# [REMOVE IF UNUSED] Option 1: Calculator app (DEFAULT)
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

# [REMOVE IF UNUSED] Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/          # SHOULD remain a single page; list deviations here
│   ├── services/
│   └── state/
└── tests/ or e2e/

# [REMOVE IF UNUSED] Option 3: Mobile + API (when "iOS/Android" detected)
api/
└── [same as backend above]

ios/ or android/
└── [platform-specific structure: feature modules, UI flows, platform tests]
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
