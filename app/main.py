from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api import tasks
from app.db import init_db

@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield

app = FastAPI(title="Tasks CRUD API", version="0.1.0", lifespan=lifespan)
app.include_router(tasks.router)

@app.get("/health")
async def health():
    return {"status": "ok"}
