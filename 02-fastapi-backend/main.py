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
