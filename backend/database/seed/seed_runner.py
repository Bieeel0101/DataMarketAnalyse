import uuid
from datetime import datetime
from ...app.core.database import SessionLocal, Base, engine
from ...app.models.market import Market


def run_seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        markets = [
            {"id": str(uuid.uuid4()), "country": "Brazil", "country_code": "BR", "language": "pt", "region": "South America"},
            {"id": str(uuid.uuid4()), "country": "United States", "country_code": "US", "language": "en", "region": "North America"},
            {"id": str(uuid.uuid4()), "country": "Japan", "country_code": "JP", "language": "ja", "region": "East Asia"},
            {"id": str(uuid.uuid4()), "country": "Vietnam", "country_code": "VN", "language": "vi", "region": "Southeast Asia"},
            {"id": str(uuid.uuid4()), "country": "South Korea", "country_code": "KR", "language": "ko", "region": "East Asia"},
        ]
        for m in markets:
            existing = db.query(Market).filter(Market.country_code == m["country_code"]).first()
            if not existing:
                db.add(Market(**m))
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
