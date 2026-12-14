from fastapi import APIRouter
from src.schema.user_auth import Register_User_Schema, Add_Product_Schema
from src.models.user_auth import Products, User
from database.database import SessionLocal
import uuid

user_router = APIRouter()
product_router = APIRouter()

@user_router.post("/register_user")
def Register_User(user:Register_User_Schema):
    
    new_user = User(
        id = str(uuid.uuid4()),
        user_name = user.user_name, 
        email = user.email,
        password = user.password
    )
    db = SessionLocal()
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@product_router.post('/add-product')
def Add_products(product:Add_Product_Schema):
    new_product = Products(
        id = str(uuid.uuid4()),
        product_name = product.product_name,
        product_des = product.product_des,
        product_price = product.product_price
    )

    db = SessionLocal()
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product
