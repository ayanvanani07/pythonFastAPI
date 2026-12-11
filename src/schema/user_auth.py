from pydantic import BaseModel



class Register_User(BaseModel):
    user_name : str
    email : str

    
class Register_User_Schema(Register_User):
    password : str