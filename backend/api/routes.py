"""
API routes for VoxSQL.
"""

from typing import Annotated

from fastapi import APIRouter, File, HTTPException, UploadFile

from backend.api.schemas import (
    HealthResponse,
    TextQueryRequest,
    TextQueryResponse,
)
from backend.database.db import initialize_database
from backend.services.data_loader import (
    get_table_columns,
    parse_uploaded_file,
    save_dataframe_to_uploaded_data,
)
from backend.services.history import save_query_history
from backend.services.query_executor import execute_query
from backend.services.sql_generator import generate_sql
from backend.services.whisper_service import transcribe_audio

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    initialize_database()
    return HealthResponse(status="ok", database="connected")

@router.get("/columns")
def columns() -> dict[str, list[str]]:
    return {"columns": get_table_columns()}


@router.post("/query/text", response_model=TextQueryResponse)
def text_query(request: TextQueryRequest) -> TextQueryResponse:
    try:
        generated_sql = generate_sql(request.question)
        results = execute_query(request.question, generated_sql)
        save_query_history(request.question, generated_sql, results)

        return TextQueryResponse(
            question=request.question,
            sql=generated_sql,
            results=results,
        )
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        ) from e


@router.post("/upload")
def upload_file(file: Annotated[UploadFile, File(...)]) -> dict[str, object]:
    try:
        df = parse_uploaded_file(file.file, file.filename or "")
        save_dataframe_to_uploaded_data(df)

        return {
            "message": "File uploaded successfully",
            "rows": len(df),
            "columns": list(df.columns),
        }
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        ) from e


@router.post("/query/voice", response_model=TextQueryResponse)
def voice_query(file: Annotated[UploadFile, File(...)]) -> TextQueryResponse:
    try:
        transcribed_text = transcribe_audio(file.file)
        generated_sql = generate_sql(transcribed_text)
        results = execute_query(transcribed_text, generated_sql)
        save_query_history(transcribed_text, generated_sql, results)

        return TextQueryResponse(
            question=transcribed_text,
            sql=generated_sql,
            results=results,
        )
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        ) from e
