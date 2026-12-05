from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# 1. Database File Setup (orders.db file apne aap ban jayegi)
DATABASE_URL = "sqlite:///./orders.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

# 2. Database Table Model (Asli Table ka Structure)
class OrderTable(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String)
    keyword = Column(String)
    city = Column(String)
    rows = Column(Integer)
    express = Column(Boolean)
    total_price = Column(String)

Base.metadata.create_all(bind=engine)

# 3. Database Connection Helper
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 4. Pydantic Request Schema
class OrderCreate(BaseModel):
    client_name: str
    keyword: str
    city: str
    rows: int = 100
    express: bool = False

app = FastAPI(title="Nikhil's Database Backend API")

# 5. POST: Saving order permanently on database
@app.post("/orders/create")
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    price = (order.rows // 100) * 10 + (20 if order.express else 0)
    db_order = OrderTable(
        client_name=order.client_name,
        keyword=order.keyword,
        city=order.city,
        rows=order.rows,
        express=order.express,
        total_price=f"${price}"
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return {"message": "Saved permanently to SQLite DB!", "order": db_order}

# 6. GET: Getting saved order from database
@app.get("/orders")
def list_orders(db: Session = Depends(get_db)):
    return db.query(OrderTable).all()
