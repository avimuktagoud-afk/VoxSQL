"""
Pydantic request/response schemas.
"""

from typing import Any, Dict, List

from pydantic import BaseModel


class TextQueryRequest(BaseModel):
    question: str


class TextQueryResponse(BaseModel):
    question: str
    sql: str
    results: List[Dict[str, Any]]


class HealthResponse(BaseModel):
    status: str
    database: str
