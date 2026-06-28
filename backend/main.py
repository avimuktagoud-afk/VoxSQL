"""
Main FastAPI Application.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes import router
from backend.database.db import initialize_database

app = FastAPI(
    title="VoxSQL Backend",
    version="1.0.0",
    description="Offline Voice-to-SQL Assistant",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.on_event("startup")
def startup():
    initialize_database()


@app.get("/")
def root():

    return {
        "message": "Welcome to VoxSQL Backend"
    }
