from fastapi import APIRouter, Depends
from app.schemas.product_schema import ProductCreateRequest, ProductResponse
from app.services.product_service import ProductService
from app.database.session import get_db

router = APIRouter(prefix="/api/v1/products", tags=["product"])

@router.post("", response_model=ProductResponse)
def create_product(req: ProductCreateRequest, business_id: str, db = Depends(get_db)):
    product = ProductService.create_product(db, business_id, req.name, req.category, req.price, req.stock)
    return product

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: str, db = Depends(get_db)):
    return ProductService.get_product(db, product_id)
