"""
API Routes for VoxSQL.
"""

from fastapi import APIRouter, File, HTTPException, UploadFile

from backend.api.schemas import (
    TextQueryRequest,
    TextQueryResponse,
    HealthResponse,
)

from backend.services.sql_generator import generate_sql
from backend.services.query_executor import execute_query
from backend.services.history import save_query_history
from backend.services.data_loader import (
    get_table_columns,
    parse_uploaded_file,
    save_dataframe_to_uploaded_data,
)
from backend.services.whisper_service import transcribe_audio
from backend.database.db import initialize_database

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
)
def health():
    initialize_database()

    return HealthResponse(
        status="healthy",
        database="connected",
    )


@router.post(
    "/query",
    response_model=TextQueryResponse,
)
def text_query(request: TextQueryRequest):

    try:

        sql = generate_sql(request.question)

        result = execute_query(
            request.question,
            sql,
        )
        save_query_history(request.question, sql, result)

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


@router.post(
    "/text-query",
    response_model=TextQueryResponse,
)
def legacy_text_query(request: TextQueryRequest):
    return text_query(request)


@router.post("/upload")
def upload_file(file: UploadFile = File(...)):
    try:
        df = parse_uploaded_file(file.file, file.filename or "")
        save_dataframe_to_uploaded_data(df)
        return {
            "rows": len(df),
            "columns": get_table_columns(),
            "preview": df.head(10).to_dict(orient="records"),
        }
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
