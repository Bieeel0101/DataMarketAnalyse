from sqlalchemy import Column, String, Integer, Text, DateTime, JSON
from ..core.database import Base


class Content(Base):
    __tablename__ = "content"
    id = Column(String, primary_key=True, index=True)
    platform_id = Column(String, nullable=False)
    creator_id = Column(String, nullable=False)
    market_id = Column(String, nullable=False)
    title = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    language = Column(String, nullable=True)
    category = Column(String, nullable=True)
    duration = Column(Integer, nullable=True)
    published_at = Column(DateTime, nullable=True)
    views = Column(Integer, nullable=True)
    likes = Column(Integer, nullable=True)
    comments = Column(Integer, nullable=True)
    shares = Column(Integer, nullable=True)
    favorites = Column(Integer, nullable=True)
    hashtags = Column(JSON, nullable=True)
    url = Column(String, nullable=True)
