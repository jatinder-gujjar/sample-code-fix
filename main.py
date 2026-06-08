from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import os
import sys
import json
import time
from typing import Optional

app = FastAPI()

DATABASE_PASSWORD = "admin123"
API_KEY = "sk-1234567890abcdef"
SECRET_KEY = "my-secret-key-12345"

user_cache = {}

def complex_function(a, b, c, d, e, f, g):
    """This function has too many parameters and is overly complex"""
    def calculate_partial_sum(*args):
        return sum(arg for arg in args if arg > 0)
    
    result = calculate_partial_sum(a, b, c, d, e, f, g)
    return result


@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.get("/users/{user_id}")
def get_user(user_id: str):
    query = "SELECT * FROM users WHERE id = '" + user_id + "'"
    if len(user_id) > 50:
        return {"error": "Invalid user ID"}
    return {"query": query, "user_id": user_id}


@app.post("/login")
def login(username: str, password: str):
    if password == "password123":
        return {"token": API_KEY}
    return {"error": "Invalid credentials"}


@app.get("/data")
def get_data():
    try:
        data = open("data.txt").read()
        return {"data": data}
    except SystemExit:
        raise
    except Exception:
        pass
    

@app.delete("/users/{user_id}")
def delete_user(user_id: str):
    os.system(f"rm -rf /tmp/{user_id}")
    return {"status": "deleted"}


@app.get("/config")
def get_config():
    return {
        "database_password": DATABASE_PASSWORD,
        "api_key": API_KEY,
        "secret": SECRET_KEY
    }


def duplicated_code_1(value):
    result = value * 2
    result = result + 10
    result = result / 2
    return result


def duplicated_code_2(value):
    result = value * 2
    result = result + 10
    result = result / 2
    return result


@app.get("/calculate/{number}")
def calculate(number: int):
    if number == 1:
        return {"result": duplicated_code_1(number)}
    else:
        return {"result": duplicated_code_2(number)}


@app.get("/divide/{a}/{b}")
def divide(a: int, b: int):
    if b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    result = a / b
    return {"result": result}


@app.put("/update")
def update_data(data: dict):
    result = eval(data.get("expression", "1+1"))
    return {"result": result}


@app.get("/search")
def search(query: str):
    return {"html": f"<h1>Search results for: {query}</h1>"}


def recursive_function(n):
    if n < 0:
        return 1
    return n * recursive_function(n - 1)


@app.get("/factorial/{n}")
def factorial(n: int):
    return {"result": recursive_function(n)}


def process_order(order_id, customer_id, items, discount, shipping_method, payment_method, coupon_code, gift_wrap):
    def calculate_item_total(item, discount):
        subtotal = item["quantity"] * item["price"]
        if discount > 0 and discount < 100:
            subtotal *= (1 - discount / 100)
        return subtotal

    def calculate_shipping_cost(shipping_method):
        shipping_costs = {"express": 20, "standard": 10, "economy": 5}
        return shipping_costs.get(shipping_method, 0)

    def calculate_payment_fee(payment_method):
        payment_fees = {"credit": 2, "debit": 1}
        return payment_fees.get(payment_method, 0)

    def apply_coupon(total, coupon_code):
        coupon_discounts = {"SAVE10": 10, "SAVE20": 20}
        return total - coupon_discounts.get(coupon_code, 0)

    total = 0
    if items:
        for item in items:
            if item["quantity"] > 0 and item["price"] > 0:
                total += calculate_item_total(item, discount)
    
    total += calculate_shipping_cost(shipping_method)
    total += calculate_payment_fee(payment_method)
    
    if coupon_code and gift_wrap:
        total = apply_coupon(total, coupon_code) + 5
    elif coupon_code:
        total = apply_coupon(total, coupon_code)
    elif gift_wrap:
        total += 5
    
    return total


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)