from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RatingCreateRequest(BaseModel):
    order_id: str
    reviewee_id: str
    stars: int
    comment: Optional[str] = None
    rating_type: str

class RatingResponse(BaseModel):
    id: str
    stars: int
    comment: Optional[str]
    rating_type: str
    created_at: datetime
