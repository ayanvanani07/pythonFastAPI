from pydantic import BaseModel    
    
class Register_User_Schema(BaseModel):
    user_name : str
    email : str
    password : str

class Add_Product_Schema(BaseModel):
    product_name : str
    product_des : str
    product_price : str
    
class Login_user(BaseModel):
    user_email:str
    password: str
    
class Get_all_user(BaseModel):
    user_name: str
    email: str
    
class Find_user(BaseModel):
    user_name: str
    email: str
    is_active : str
    
    
