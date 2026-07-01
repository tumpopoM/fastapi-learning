from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Coffee", "price": 50},
    {"id": 2, "name": "Tea", "price": 40},
]

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}

@app.get("/products")
def get_products():
    return products

@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {"message": "Product not found"}