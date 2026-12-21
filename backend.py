# backend.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="CRUD Backend API")

# Product Data Model
class Product(BaseModel):
    name: str
    category: str
    price: float
    stock: int 

# In-memory database
db: Dict[int, Product] = {
    1: Product(name="Wireless Mouse", category="Electronics", price=25.99, stock=50),
    2: Product(name="Mechanical Keyboard", category="Electronics", price=89.99, stock=20)
}

# --- CREATE ---
@app.post("/products/{product_id}", status_code=201)
def create_product(product_id: int, product: Product):
    if product_id in db:
        raise HTTPException(status_code=400, detail="Product ID already exists.")
    db[product_id] = product
    return {"message": "Product created successfully", "product": product}

# --- READ (ALL) ---
@app.get("/products")
def read_all_products():
    return db

# --- READ (ONE) ---
@app.get("/products/{product_id}")
def read_product(product_id: int):
    if product_id not in db:
        raise HTTPException(status_code=404, detail="Product not found.")
    return db[product_id]

# --- UPDATE ---
@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product):
    if product_id not in db:
        raise HTTPException(status_code=404, detail="Product not found.")
    db[product_id] = updated_product
    return {"message": "Product updated successfully", "product": updated_product}

# --- DELETE ---
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id not in db:
        raise HTTPException(status_code=404, detail="Product not found.")
    deleted_item = db.pop(product_id)
    return {"message": f"Product {product_id} deleted successfully", "deleted": deleted_item}
