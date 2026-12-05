from fastapi import FastAPI

app = FastAPI(title="Nikhil's Scraping & Backend API")

@app.get("/")
def home():
    return {
        "status": "online",
        "developer": "Nikhil",
        "message": "Welcome to my first Python Backend API!"
    }

@app.get("/scrape/estimate")
def estimate_price(keyword: str = "dentists", city: str = "Texas", rows: int = 800):
    price = (rows // 100) * 10
    return {
        "keyword": keyword,
        "city": city,
        "rows": rows,
        "estimated_price": f"${price}"
    }


@app.get("/product/{product_name}")
def products(product_name: str, price: int, discount: int = 10):
    final_price = price -(price * discount/100)
    return {
        "product": product_name,
        "original_price": price,
        "discount_percent": discount,
        "final_price": final_price
    }
