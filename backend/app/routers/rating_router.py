from fastapi import APIRouter, Depends
from app.schemas.rating_schema import RatingCreateRequest, RatingResponse
from app.services.rating_service import RatingService
from app.database.session import get_db

router = APIRouter(prefix="/api/v1/ratings", tags=["rating"])

@router.post("", response_model=RatingResponse)
def create_rating(req: RatingCreateRequest, db = Depends(get_db)):
    rating = RatingService.create_rating(db, req.order_id, "user_id", req.reviewee_id, req.stars, req.rating_type, req.comment)
    return rating
