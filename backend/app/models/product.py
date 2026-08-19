from sqlalchemy import Column, String, Float, Boolean, DateTime, ForeignKey, Numeric, Text, Integer
from datetime import datetime
import uuid
from app.database.base import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    business_id = Column(String(36), ForeignKey("businesses.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    is_available = Column(Boolean, default=True)
    stock = Column(Integer, default=0)
    image_url = Column(String(500), nullable=True)
    average_rating = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
