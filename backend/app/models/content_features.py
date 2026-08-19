from sqlalchemy import Column, String, Integer, Float, Boolean
from ..core.database import Base


class ContentFeatures(Base):
    __tablename__ = "content_features"
    id = Column(String, primary_key=True, index=True)
    content_id = Column(String, nullable=False, unique=True)
    hook_type = Column(String, nullable=True)
    emotion = Column(String, nullable=True)
    topic = Column(String, nullable=True)
    format = Column(String, nullable=True)
    speech_ratio = Column(Float, nullable=True)
    cut_frequency = Column(Integer, nullable=True)
    cta_type = Column(String, nullable=True)
    visual_style = Column(String, nullable=True)
    background_music = Column(Boolean, nullable=True)
    subtitles = Column(Boolean, nullable=True)
    text_overlay = Column(Boolean, nullable=True)
