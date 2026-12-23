from fastapi import FastAPI
from .database import Base, engine
from .controllers import users, products, carts, orders

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-commerce Layered Architecture API",
    description="Controller → Service → Repository → Database",
    version="1.0.0",
)

app.include_router(users.router)
app.include_router(products.router)
app.include_router(carts.router)
app.include_router(orders.router)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "message": "E-commerce API is running"}
