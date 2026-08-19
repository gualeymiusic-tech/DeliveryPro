from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class OrderItemCreateRequest(BaseModel):
    product_id: str
    quantity: int

class OrderCreateRequest(BaseModel):
    business_id: str
    delivery_latitude: float
    delivery_longitude: float
    delivery_address: str
    items: List[OrderItemCreateRequest]

class OrderResponse(BaseModel):
    id: str
    status: str
    total: float
    delivery_address: str
    created_at: datetime
