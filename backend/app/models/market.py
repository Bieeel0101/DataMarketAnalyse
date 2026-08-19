from sqlalchemy import Column, String
from ..core.database import Base


class Market(Base):
    __tablename__ = "markets"
    id = Column(String, primary_key=True, index=True)
    country = Column(String, nullable=False)
    country_code = Column(String(2), nullable=False)
    language = Column(String, nullable=True)
    region = Column(String, nullable=True)
