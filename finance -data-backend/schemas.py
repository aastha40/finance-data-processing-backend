from pydantic import BaseModel
from datetime import date
from typing import Optional

# USER SCHEMAS
class UserCreate(BaseModel):
    name: str
    email: str
    role: str      # admin / analyst / viewer
    status: Optional[str] = "active"


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    status: str

    class Config:
        from_attributes = True


# FINANCIAL RECORD SCHEMAS
class RecordCreate(BaseModel):
    amount: float
    type: str      # income / expense
    category: str
    date: date
    notes: Optional[str] = None
    user_id: int


class RecordResponse(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    date: date
    notes: Optional[str]
    user_id: int

    class Config:
        from_attributes = True