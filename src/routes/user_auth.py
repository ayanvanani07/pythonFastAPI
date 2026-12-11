from fastapi import APIRouter
user_router = APIRouter()




from src.schema.user_auth import Register_User_Schema,Register_User
@user_router.post("/register_user",response_model=Register_User)
def Register_User(user:Register_User_Schema):
    
    from src.models.user_auth import User
    import uuid
    new_user = User(
        id = str(uuid.uuid4()),
        user_name = user.user_name, 
        email = user.email,
        password = user.password
    )
    from database.database import SessionLocal
    db = SessionLocal()
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"name":user.user_name}