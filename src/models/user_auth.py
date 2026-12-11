from sqlalchemy import Column,String, Boolean, DateTime
from database.database import Base
from datetime import datetime


class User(Base):
    __tablename__ = 'users'
    id = Column(String, primary_key=True, nullable=False)
    user_name = Column(String, nullable=False)
    password  = Column(String, nullable=False)
    email = Column(String, nullable=False)
    is_active= Column(Boolean, default=True, nullable=False)
    is_verified = Column(Boolean, default=False,nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
    modified_at = Column(DateTime, default=datetime.now, nullable=False)
    is_deleted = Column(Boolean, default=False, nullable=False)
    
class Products(Base):
    __tablename__ = 'products'
    id = Column(String, primary_key=True, nullable=False)
    product_name = Column(String, nullable=False)
    product_des = Column(String, nullable=False)
    product_price= Column(String, nullable=False)
    product_created_at = Column(DateTime, default=datetime.now, nullable=False)
    product_modified_at = Column(Boolean,default=True, nullable=False)

