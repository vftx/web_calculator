# Data Model

## CalculationRequest
- **Fields**:
  - `a: float` — operand A; validated within ±1e9.
  - `b: float` — operand B; validated within ±1e9.
  - `op: string` — one of `"+" | "-" | "*" | "/"`.
- **Validation rules**:
  - Reject NaN or null values.
  - Reject strings outside the operator enum.
- **Notes**: No persistence; each request is stateless.

## CalculationResponse
- **Fields**:
  - `result: float | null` — numeric outcome rounded to 6 decimal places; null when errors occur (e.g., divide by zero).
  - `message: string | None` — optional human-readable explanation for errors.
  - `op: string` — echoes the operator for UI confirmation.
- **Validation rules**:
  - When `result` is null, `message` MUST be non-empty.
  - When `result` is not null, `message` SHOULD be omitted.

## Error Envelope (implicit)
- Backend still responds 200 for handled math errors; HTTP 400 reserved for malformed JSON or missing fields.
