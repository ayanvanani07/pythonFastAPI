from fastapi import APIRouter,HTTPException
from src.schema.user_auth import Register_User_Schema, Add_Product_Schema, Login_user, Get_all_user,Find_user,Update_user
from src.models.user_auth import Products, User
from database.database import SessionLocal
from src.utils.user_auth import get_user_by_email
import uuid

db = SessionLocal()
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
    
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

@user_router.post('/login-user')
def login_user(user:Login_user):
    find_user_email = db.query(User).filter(User.email== user.user_email).first()
    
    if not find_user_email :
        return 'user Not found'
    
    if find_user_email.password != user.password:
        return 'invalid password' 
    
    return find_user_email

@user_router.get('/get_all_user', response_model=list[Get_all_user])
def get_all_user():
    find_all_user = db.query(User).all()
    
    if not find_all_user:
        raise HTTPException(status_code=400, details='record not found')
    
    return find_all_user
    
    
@user_router.get("/user/{user_email}", response_model=Get_all_user)
def get_user(user_email:str):
    find_user = get_user_by_email(user_email, db)
    
    return find_user

@user_router.delete("/user/{user_email}")
def find_one_user(user_email:str):
    find_user = get_user_by_email(user_email, db)
    
    if find_user.is_deleted:
        raise HTTPException(status_code=400, details='record already deleted')
    else:
        find_user.is_deleted=True
    
    # db.delete(find_user)
    db.commit()
    db.refresh(find_user)
    return "user deleted"


@user_router.put("/user/{user_email}")
def update_user(user_email:str,user_data:Update_user):
    find_user = get_user_by_email(user_email, db)
    
    if user_data.email:
        find_user.email = user_data.email

    if user_data.user_name:
        find_user.user_name=user_data.user_name

    # db.delete(find_user)
    db.commit()
    db.refresh(find_user)
    return find_user


@user_router.patch("/user/{user_email}")
def Update_User(user_email:str, user_data:Update_user):
    find_user = get_user_by_email(user_email,db)
     
    new_user_schema_without_none = user_data.model_dump(exclude_none=True)
    
    for key,values in new_user_schema_without_none.items():
            setattr(find_user, key, values)
        
    db.commit()
    db.refresh(find_user)
    
    return {"message":"User Updated Successfully","data":find_user}