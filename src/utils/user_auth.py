from database.database import SessionLocal
from src.models.user_auth import User
from fastapi import HTTPException
db = SessionLocal()

def get_user_by_email(email,db):
    find_user = db.query(User).filter(User.email == email).first()
    if not find_user:
        raise HTTPException(status_code=400, detail='user not found')
    
    return find_user