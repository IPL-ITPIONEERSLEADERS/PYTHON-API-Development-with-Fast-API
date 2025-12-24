from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Account(Base):
    __tablename__ = "accounts"
    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String(100), unique=True, index=True)
    solde = Column(Float, default=0.0)
    client_id = Column(Integer, ForeignKey("clients.id"))
    owner = relationship("Client", back_populates="accounts")