from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import os
import sys
import json
import time
from typing import Optional
# import random  # Unused import - Code smell

app = FastAPI()

# Hard-coded credentials - Security Issue
DATABASE_PASSWORD = "admin123"
API_KEY = "sk-1234567890abcdef"
SECRET_KEY = "my-secret-key-12345"

# Global variable - Code smell
user_cache = {}

def complex_function(a, b, c, d, e, f, g):  # Too many parameters - Code smell
    """This function has too many parameters and is overly complex"""
    result = 0
    if a > 0:
        if b > 0:
            if c > 0:
                if d > 0:
                    if e > 0:
                        if f > 0:
                            if g > 0:  # Deeply nested - Code smell
                                result = a + b + c + d + e + f + g
                            else:
                                result = a + b + c + d + e + f
                        else:
                            result = a + b + c + d + e
                    else:
                        result = a + b + c + d
                else:
                    result = a + b + c
            else:
                result = a + b
        else:
            result = a
    return result


@app.get("/")
def read_root():
    x = 10  # Unused variable - Code smell
    return {"message": "Hello World"}


@app.get("/users/{user_id}")
def get_user(user_id: str):
    # SQL Injection vulnerability
    query = "SELECT * FROM users WHERE id = '" + user_id + "'"  # Security issue
    # Magic number - Code smell
    if len(user_id) > 50:
        return {"error": "Invalid user ID"}
    return {"query": query, "user_id": user_id}


@app.post("/login")
def login(username: str, password: str):
    # Hardcoded password comparison - Security issue
    if password == "password123":
        return {"token": API_KEY}
    return {"error": "Invalid credentials"}


@app.get("/data")
def get_data():
    try:
        # Broad exception catching - Code smell
        data = open("data.txt").read()
        return {"data": data}
    except Exception as e:  # Fixed SonarQube issue by specifying exception class and re-raising SystemExit
        if isinstance(e, SystemExit):
            raise
        pass  # Empty except - Bad practice
    

@app.delete("/users/{user_id}")
def delete_user(user_id: str):
    # No error handling - Bug
    os.system(f"rm -rf /tmp/{user_id}")  # Command injection - Security issue
    return {"status": "deleted"}


@app.get("/config")
def get_config():
    # Exposing sensitive information
    return {
        "database_password": DATABASE_PASSWORD,
        "api_key": API_KEY,
        "secret": SECRET_KEY
    }


def duplicated_code_1(value):
    # Duplicated code block 1
    result = value * 2
    result = result + 10
    result = result / 2
    return result


def duplicated_code_2(value):
    # Duplicated code block 2 (same as above)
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


# Dead code - Code smell
# def old_function():
#     print("This is old code")
#     return True


@app.get("/divide/{a}/{b}")
def divide(a: int, b: int):
    # No zero division check - Bug
    result = a / b
    return {"result": result}


@app.put("/update")
def update_data(data: dict):
    # Using eval - Security issue
    result = eval(data.get("expression", "1+1"))
    return {"result": result}


@app.get("/search")
def search(query: str):
    # XSS vulnerability - returning user input without sanitization
    return {"html": f"<h1>Search results for: {query}</h1>"}


def recursive_function(n):
    # Missing base case check can cause stack overflow
    if n < 0:
        return 1
    return n * recursive_function(n - 1)


@app.get("/factorial/{n}")
def factorial(n: int):
    return {"result": recursive_function(n)}


# Function with cognitive complexity
def process_order(order_id, customer_id, items, discount, shipping_method, payment_method, coupon_code, gift_wrap):
    total = 0
    if items:
        for item in items:
            if item["quantity"] > 0:
                if item["price"] > 0:
                    subtotal = item["quantity"] * item["price"]
                    if discount > 0:
                        if discount < 100:
                            subtotal = subtotal * (1 - discount / 100)
                    total += subtotal
    
    if shipping_method == "express":
        total += 20
    elif shipping_method == "standard":
        total += 10
    elif shipping_method == "economy":
        total += 5
    
    if payment_method == "credit":
        total += 2
    elif payment_method == "debit":
        total += 1
    
    if coupon_code:
        if coupon_code == "SAVE10":
            total -= 10
        elif coupon_code == "SAVE20":
            total -= 20
    
    if gift_wrap:
        total += 5
    
    return total


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)  # Binding to 0.0.0.0 - Security concern