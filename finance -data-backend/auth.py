from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import models


# database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# check user role
def get_current_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.status != "active":
        raise HTTPException(status_code=403, detail="User is inactive")

    return user


# admin only access
def admin_required(user: models.User):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")


# analyst or admin access
def analyst_or_admin(user: models.User):
    if user.role not in ["admin", "analyst"]:
        raise HTTPException(status_code=403, detail="Access denied")


# viewer access (all roles allowed)
def viewer_access(user: models.User):
    if user.role not in ["admin", "analyst", "viewer"]:
        raise HTTPException(status_code=403, detail="Access denied")