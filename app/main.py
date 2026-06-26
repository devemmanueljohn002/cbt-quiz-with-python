from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.init_db import init_db

from app.routers import (
    auth,
    quizzes,
    questions,
    attempts
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
init_db()

app.include_router(auth.router)
app.include_router(quizzes.router)
app.include_router(questions.router)
app.include_router(attempts.router)

@app.get("/")
def root():
    return {
        "message": "Quiz Platform API Running"
    }