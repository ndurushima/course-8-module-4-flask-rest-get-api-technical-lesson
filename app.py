# app.py

from flask import Flask, jsonify, request

app = Flask(__name__)

# Mock product data
data = [
    {"id": 1, "name": "Laptop", "price": 899.99, "category": "electronics"},
    {"id": 2, "name": "Book", "price": 14.99, "category": "books"},
    {"id": 3, "name": "Desk", "price": 199.99, "category": "furniture"},
]

@app.route('/')
def index():
    return "Welcome"

# TODO: Implement GET /products to return all products or filter by category

# TODO: Implement GET /products/<id> to return a single product by ID

if __name__ == "__main__":
    app.run(debug=True)
