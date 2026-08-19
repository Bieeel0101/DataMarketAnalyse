from sqlalchemy import Column, String, Integer, DateTime, Float
from ..core.database import Base


class ContentPerformance(Base):
    __tablename__ = "content_performance"
    id = Column(String, primary_key=True, index=True)
    content_id = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    views = Column(Integer, nullable=True)
    likes = Column(Integer, nullable=True)
    comments = Column(Integer, nullable=True)
    shares = Column(Integer, nullable=True)
    favorites = Column(Integer, nullable=True)
    engagement_rate = Column(Float, nullable=True)
    growth_velocity = Column(Float, nullable=True)
