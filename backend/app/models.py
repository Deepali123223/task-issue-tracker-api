from sqlalchemy import Column, DateTime, Integer, String, func
from .database import Base


class Issue(Base):
    __tablename__ = "issues"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(1000), default="")
    status = Column(String(50), default="open")
    created_at = Column(DateTime(timezone=True), server_default=func.now())