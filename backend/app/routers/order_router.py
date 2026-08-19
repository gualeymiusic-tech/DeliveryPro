from fastapi import APIRouter, Depends
from app.schemas.order_schema import OrderCreateRequest, OrderResponse
from app.services.order_service import OrderService
from app.database.session import get_db
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/api/v1/orders", tags=["order"])

@router.post("", response_model=OrderResponse)
def create_order(req: OrderCreateRequest, user_id: str = Depends(get_current_user), db = Depends(get_db)):
    order = OrderService.create_order(db, user_id, req.business_id, req.delivery_latitude, req.delivery_longitude, req.delivery_address, [item.dict() for item in req.items])
    return order

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: str, db = Depends(get_db)):
    return OrderService.get_order(db, order_id)
