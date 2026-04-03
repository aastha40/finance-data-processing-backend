from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


# User table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    role = Column(String(20), nullable=False)   # admin / analyst / viewer
    status = Column(String(20), default="active")

    # relationship with financial records
    records = relationship("FinancialRecord", back_populates="owner")


# Financial Records table
class FinancialRecord(Base):
    __tablename__ = "financial_records"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    type = Column(String(20), nullable=False)   # income / expense
    category = Column(String(50))
    date = Column(Date)
    notes = Column(String(200))

    user_id = Column(Integer, ForeignKey("users.id"))

    # relationship with user
    owner = relationship("User", back_populates="records")