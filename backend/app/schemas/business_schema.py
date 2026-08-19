from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class BusinessCreateRequest(BaseModel):
    name: str
    business_type: str
    latitude: float
    longitude: float
    address: str
    city: str
    phone: str
    email: EmailStr

class BusinessResponse(BaseModel):
    id: str
    name: str
    business_type: str
    address: str
    city: str
    average_rating: float
    created_at: datetime
