from fastapi import APIRouter, Depends
from app.services.delivery_service import DeliveryService
from app.database.session import get_db

router = APIRouter(prefix="/api/v1/delivery", tags=["delivery"])

@router.post("/{order_id}/assign/{driver_id}")
def assign_delivery(order_id: str, driver_id: str, db = Depends(get_db)):
    delivery = DeliveryService.assign_order_to_driver(db, order_id, driver_id)
    return {"delivery_id": delivery.id, "status": delivery.status}
