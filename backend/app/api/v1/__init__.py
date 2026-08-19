from fastapi import APIRouter

router = APIRouter()

from .routes import markets

router.include_router(markets.router, prefix="/markets", tags=["markets"])
