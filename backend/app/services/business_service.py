from app.models.business import Business
from app.core.exceptions import BusinessNotFound
import uuid

class BusinessService:
    @staticmethod
    def create_business(db, owner_id: str, name: str, business_type: str, latitude: float, longitude: float, address: str, city: str, phone: str, email: str):
        business = Business(
            id=str(uuid.uuid4()),
            owner_id=owner_id,
            name=name,
            business_type=business_type,
            latitude=latitude,
            longitude=longitude,
            address=address,
            city=city,
            phone=phone,
            email=email
        )
        db.add(business)
        db.commit()
        db.refresh(business)
        return business
    
    @staticmethod
    def get_business(db, business_id: str):
        business = db.query(Business).filter(Business.id == business_id).first()
        if not business:
            raise BusinessNotFound()
        return business
