from fastapi import APIRouter, Depends
from app.schemas.business_schema import BusinessCreateRequest, BusinessResponse
from app.services.business_service import BusinessService
from app.database.session import get_db
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/api/v1/businesses", tags=["business"])

@router.post("", response_model=BusinessResponse)
def create_business(req: BusinessCreateRequest, user_id: str = Depends(get_current_user), db = Depends(get_db)):
    business = BusinessService.create_business(db, user_id, req.name, req.business_type, req.latitude, req.longitude, req.address, req.city, req.phone, req.email)
    return business

@router.get("/{business_id}", response_model=BusinessResponse)
def get_business(business_id: str, db = Depends(get_db)):
    return BusinessService.get_business(db, business_id)
