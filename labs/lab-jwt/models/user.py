from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):
    __tablename__ = "app_users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(128), unique=True, index=True)  # login = email
    hashed_password = Column(String(255))
    user_role = Column(String(20), default="user")  # "user" ou "admin"