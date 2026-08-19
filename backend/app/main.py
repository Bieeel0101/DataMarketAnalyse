from fastapi import FastAPI
from .api.v1 import router as api_v1_router
from .core.database import engine, Base

app = FastAPI(title="Market Intelligence - Backend")

# create tables
Base.metadata.create_all(bind=engine)

app.include_router(api_v1_router, prefix="/api/v1")

@app.get("/health")
def health():
    return {"status": "ok"}
