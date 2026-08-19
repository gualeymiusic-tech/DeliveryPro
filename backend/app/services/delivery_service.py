from app.models.driver import Delivery, Driver
import uuid

class DeliveryService:
    @staticmethod
    def assign_order_to_driver(db, order_id: str, driver_id: str):
        delivery = Delivery(
            id=str(uuid.uuid4()),
            order_id=order_id,
            driver_id=driver_id,
            status="assigned"
        )
        db.add(delivery)
        db.commit()
        db.refresh(delivery)
        return delivery
