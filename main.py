from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World!"}

# =====test api======
@app.get("/about")
def about():
    return {"message": "This is a FastAPI application."}


@app.get("/users/{user_id}")
def get_user_id(user_id: int):
    return {"user": {user_id}}


@app.get("/users/{user_id}/items/{item_name}")
def get_user_item(user_id: int, item_name: str):
    return {
        "user": user_id,
        "item" : item_name
    }

# Above were the path parameters, now we will see query parameters
# 1) Basic query paramters
@app.get("/products")
def get_products(limit : int):
    return {"limit" : limit}

#  2) default values 
@app.get("/products")
def get_products(limit : int = 5):
    return {"limit" : limit}

# 3) Multiple query parameters
@app.get("/products1")
def get_products(limit: int = 5, offers: int = 9):
    return {
        "limit" : limit,
        "offers" : offers
    }

# 4) Optional query parameters
from typing import Optional

@app.get("/search")
def search_items(q : Optional[str] = None):
    return {"qery" : q}

@app.get("/products2")
def get_products(limits: int = 5, skip : Optional[str] = None):
    return {
        "limits" : limits,
        "skip" : skip
    }

# ===================POST===============
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

@app.post("/users/")
def create_user(user : User):
    return {
        "message" : "User created successfully",
        "data" : user

    }

class Item(BaseModel):
    name : str
    price : float

@app.post("/items/")
def create_item(item : Item):
    return {
        "message" : "Item created successfully",
        "data" : item
    }

class Product(BaseModel):
    color : str
    size : str 

@app.post("/products/")
def get_prodcut_details(product: Product):
    return {
        "message" : "Thanks for purchasing",
        "data" : product
    }


# =======================PUT=======================
from pydantic import BaseModel
from typing import Optional

class UserUpdate(BaseModel):
    name : str
    age : int

@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserUpdate):
    return {
        "message" : "User updated successfuly",
        "user_id" : 
    }