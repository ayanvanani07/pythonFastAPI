from pydantic import BaseModel    
    
class Register_User_Schema(BaseModel):
    user_name : str
    email : str
    password : str

class Add_Product_Schema(BaseModel):
    product_name : str
    product_des : str
    product_price : str
    
