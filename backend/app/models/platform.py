from sqlalchemy import Column, String
from ..core.database import Base


class Platform(Base):
    __tablename__ = "platforms"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=True)
    country = Column(String, nullable=True)
