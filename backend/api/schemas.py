"""
Pydantic request/response schemas.
"""

from pydantic import BaseModel
from typing import Any


class TextQueryRequest(BaseModel):
    question: str


class TextQueryResponse(BaseModel):
    question: str
    sql: str
    results: list[dict[str, Any]]


class HealthResponse(BaseModel):
    status: str
    database: str