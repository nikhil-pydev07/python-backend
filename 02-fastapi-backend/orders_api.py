from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Nikhil's Scraping & Backend API")

# HTML Frontend ko Backend se baat karne ki permission dena
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Pydantic Security Guard (Exact format/schema of data)
class ScrapeOrder(BaseModel):
    client_name: str
    keyword: str
    city: str
    rows: int = 100        # Optional (default 100)
    express: bool = False  # Optional (default False)

# 2. Fake Database (Saving orders in a list)
orders_db = []

# 3. POST Endpoint (For receiving & saving new order)
@app.post("/orders/create")
def create_order(order: ScrapeOrder):
    price = (order.rows // 100) * 10
    if order.express:
        price += 20

    new_order = {
        "order_id": len(orders_db) + 1,
        "client_name": order.client_name,
        "keyword": order.keyword,
        "city": order.city,
        "rows": order.rows,
        "express": order.express,
        "total_price": f"${price}",
        "status": "Pending"
    }
    orders_db.append(new_order)
    return {"message": "Order created successfully!", "order": new_order}

# 4. GET Endpoint (To see all saved orders)
@app.get("/orders")
def get_all_orders():
    return {"total_orders": len(orders_db), "orders": orders_db}

@app.get("/orders/{order_id}")
def orders(order_id: int):
    for order in orders_db:
        if order["order_id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")
