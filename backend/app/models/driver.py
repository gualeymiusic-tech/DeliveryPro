from sqlalchemy import Column, String, Float, Boolean, DateTime, ForeignKey, Numeric, Integer
from datetime import datetime
import uuid
from app.database.base import Base

class Delivery(Base):
    __tablename__ = "deliveries"
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False)
    driver_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    status = Column(String(50), default="assigned")
    current_latitude = Column(Numeric(10, 8), nullable=True)
    current_longitude = Column(Numeric(10, 8), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Driver(Base):
    __tablename__ = "drivers"
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    license_number = Column(String(50), nullable=False)
    vehicle_type = Column(String(50), nullable=False)
    is_active = Column(Boolean, default=True)
    is_online = Column(Boolean, default=False)
    average_rating = Column(Float, default=0.0)
    total_deliveries = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
