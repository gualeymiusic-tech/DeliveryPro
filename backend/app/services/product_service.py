from app.models.product import Product
from app.core.exceptions import ProductNotFound
import uuid

class ProductService:
    @staticmethod
    def create_product(db, business_id: str, name: str, category: str, price: float, stock: int = 0):
        product = Product(
            id=str(uuid.uuid4()),
            business_id=business_id,
            name=name,
            category=category,
            price=price,
            stock=stock,
            is_available=True
        )
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
    
    @staticmethod
    def get_product(db, product_id: str):
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise ProductNotFound()
        return product
