from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator

MAX_OPERAND_VALUE = 1_000_000_000


class CalculationRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    a: float = Field(..., description="First operand (|value| <= 1e9)")
    b: float = Field(..., description="Second operand (|value| <= 1e9)")
    op: Literal['+', '-', '*', '/'] = Field(..., description="Arithmetic operator")

    @field_validator('a', 'b')
    @classmethod
    def ensure_bounds(cls, value: float) -> float:
        if not value == value or value is None:  # NaN check
            raise ValueError('Operands must be numeric')
        if abs(value) > MAX_OPERAND_VALUE:
            raise ValueError(f'Operands must be within ±{MAX_OPERAND_VALUE}')
        return value

    @field_validator('op')
    @classmethod
    def ensure_operator(cls, value: str) -> str:
        if value not in {'+', '-', '*', '/'}:
            raise ValueError('Operator must be one of +, -, *, /')
        return value


class CalculationResponse(BaseModel):
    result: Optional[float] = Field(None, description='Calculated result or null on error')
    message: Optional[str] = Field(None, description='Friendly error explanation')
    op: Literal['+', '-', '*', '/'] = Field(..., description='Operator applied to operands')
