from fastapi import APIRouter

from backend.src.schemas import CalculationRequest, CalculationResponse
from backend.src.services import operations

router = APIRouter()

_OPERATION_MAP = {
    '+': operations.add,
    '-': operations.subtract,
    '*': operations.multiply,
}


@router.post("/calculate", response_model=CalculationResponse)
async def calculate_endpoint(payload: CalculationRequest) -> CalculationResponse:
    if payload.op == '/':
        result, message = operations.divide_safe(payload.a, payload.b)
    else:
        operation = _OPERATION_MAP[payload.op]
        result = operation(payload.a, payload.b)
        message = None

    return CalculationResponse(result=result, message=message, op=payload.op)
