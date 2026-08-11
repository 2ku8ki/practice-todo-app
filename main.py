from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models.database import init_db
from routers import todos

app = FastAPI(
    title="Practice Todo API",
    description="해커톤 사전 연습용 — FastAPI + SQLite 감 익히기 (본선 프로젝트와 무관)",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}


app.include_router(todos.router)
