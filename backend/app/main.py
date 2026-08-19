from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.routers import auth_router, business_router, product_router, order_router, delivery_router, rating_router
from app.database.session import engine
from app.database.base import Base

settings = get_settings()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Multi-tenant delivery platform SaaS"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(auth_router.router)
app.include_router(business_router.router)
app.include_router(product_router.router)
app.include_router(order_router.router)
app.include_router(delivery_router.router)
app.include_router(rating_router.router)

@app.get(f"{settings.API_V1_PREFIX}/")
def root():
    return {"message": "DeliveryPro API"}
