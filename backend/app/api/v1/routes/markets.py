from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.schemas.market import MarketOut
from backend.app.models.market import Market as MarketModel
from backend.app.api.v1.dependencies import get_db

router = APIRouter()


@router.get("/", response_model=list[MarketOut])
def list_markets(db: Session = Depends(get_db)):
    stmt = select(MarketModel)
    results = db.execute(stmt).scalars().all()
    return results
