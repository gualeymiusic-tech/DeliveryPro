from app.models.order import Order, OrderItem
from app.models.product import Product
from app.core.exceptions import OrderNotFound
import uuid

class OrderService:
    @staticmethod
    def create_order(db, client_id: str, business_id: str, delivery_latitude: float, delivery_longitude: float, delivery_address: str, items_data: list):
        subtotal = 0
        items_to_add = []
        
        for item_data in items_data:
            product = db.query(Product).filter(Product.id == item_data["product_id"]).first()
            if not product:
                raise Exception("Product not found")
            
            item_total = float(product.price) * item_data["quantity"]
            subtotal += item_total
            items_to_add.append((product, item_data["quantity"], item_total))
        
        tax = subtotal * 0.18
        total = subtotal + tax + 50
        
        order = Order(
            id=str(uuid.uuid4()),
            client_id=client_id,
            business_id=business_id,
            delivery_latitude=delivery_latitude,
            delivery_longitude=delivery_longitude,
            delivery_address=delivery_address,
            subtotal=subtotal,
            tax=tax,
            total=total
        )
        db.add(order)
        db.flush()
        
        for product, quantity, item_total in items_to_add:
            order_item = OrderItem(
                id=str(uuid.uuid4()),
                order_id=order.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=float(product.price),
                total_price=item_total
            )
            db.add(order_item)
            product.stock -= quantity
        
        db.commit()
        db.refresh(order)
        return order
    
    @staticmethod
    def get_order(db, order_id: str):
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            raise OrderNotFound()
        return order
