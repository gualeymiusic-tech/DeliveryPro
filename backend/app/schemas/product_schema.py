from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ProductCreateRequest(BaseModel):
    name: str
    category: str
    price: float
    stock: int = 0
    image_url: Optional[str] = None

class ProductResponse(BaseModel):
    id: str
    name: str
    category: str
    price: float
    stock: int
    average_rating: float
    created_at: datetime
