from app.models.rating import Rating
import uuid

class RatingService:
    @staticmethod
    def create_rating(db, order_id: str, reviewer_id: str, reviewee_id: str, stars: int, rating_type: str, comment: str = None):
        rating = Rating(
            id=str(uuid.uuid4()),
            order_id=order_id,
            reviewer_id=reviewer_id,
            reviewee_id=reviewee_id,
            stars=stars,
            comment=comment,
            rating_type=rating_type
        )
        db.add(rating)
        db.commit()
        db.refresh(rating)
        return rating
