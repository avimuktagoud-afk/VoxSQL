"""
API Routes for VoxSQL.
"""

from fastapi import APIRouter, HTTPException

from backend.api.schemas import (
    TextQueryRequest,
    TextQueryResponse,
    HealthResponse,
)

from backend.services.sql_generator import generate_sql
from backend.services.query_executor import execute_query
from backend.services.whisper_service import transcribe_audio

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
)
def health():

    return HealthResponse(
        status="healthy",
        database="connected",
    )


@router.post(
    "/text-query",
    response_model=TextQueryResponse,
)
def text_query(request: TextQueryRequest):

    try:

        sql = generate_sql(request.question)

        result = execute_query(
            request.question,
            sql,
        )

        return TextQueryResponse(
            question=request.question,
            sql=sql,
            results=result,
        )

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.post("/voice-query")
def voice_query():

    question = transcribe_audio("sample.wav")

    sql = generate_sql(question)

    result = execute_query(
        question,
        sql,
    )

    return {
        "question": question,
        "sql": sql,
        "results": result,
    }