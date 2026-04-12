from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.api import router
from app.database import Base, engine


@asynccontextmanager
async def lifespan(_: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="Council Complaints", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")

frontend_build = Path("/app/frontend/build")


@app.get("/{full_path:path}", include_in_schema=False)
async def spa_fallback(full_path: str):
    requested = frontend_build / full_path
    if full_path and requested.exists() and requested.is_file():
        return FileResponse(requested)
    index_path = frontend_build / "index.html"
    if index_path.exists():
        return FileResponse(index_path)
    return {"message": "Frontend build not found", "path": full_path}
