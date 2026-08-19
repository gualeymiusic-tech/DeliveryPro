from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text
from datetime import datetime
import uuid
from app.database.base import Base

class Rating(Base):
    __tablename__ = "ratings"
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False)
    reviewer_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    reviewee_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    stars = Column(Integer, nullable=False)
    comment = Column(Text, nullable=True)
    rating_type = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
