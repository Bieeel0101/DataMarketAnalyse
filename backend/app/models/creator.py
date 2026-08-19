from sqlalchemy import Column, String, Integer
from ..core.database import Base


class Creator(Base):
    __tablename__ = "creators"
    id = Column(String, primary_key=True, index=True)
    platform_id = Column(String, nullable=False)
    username = Column(String, nullable=False)
    display_name = Column(String, nullable=True)
    country_code = Column(String(2), nullable=True)
    followers = Column(Integer, nullable=True)
    category = Column(String, nullable=True)
    avg_views = Column(Integer, nullable=True)
    avg_engagement = Column(Integer, nullable=True)
