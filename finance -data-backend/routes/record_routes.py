from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import SessionLocal
import models
import schemas

router = APIRouter()


# database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE RECORD
@router.post("/records", response_model=schemas.RecordResponse)
def create_record(record: schemas.RecordCreate, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(models.User.id == record.user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_record = models.FinancialRecord(
        amount=record.amount,
        type=record.type,
        category=record.category,
        date=record.date,
        notes=record.notes,
        user_id=record.user_id
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return new_record


# GET ALL RECORDS
@router.get("/records", response_model=list[schemas.RecordResponse])
def get_records(db: Session = Depends(get_db)):

    records = db.query(models.FinancialRecord).all()
    return records


# FILTER RECORDS
@router.get("/records/filter")
def filter_records(
    type: str = Query(None),
    category: str = Query(None),
    db: Session = Depends(get_db)
):

    query = db.query(models.FinancialRecord)

    if type:
        query = query.filter(models.FinancialRecord.type == type)

    if category:
        query = query.filter(models.FinancialRecord.category == category)

    records = query.all()

    return records


# UPDATE RECORD
@router.put("/records/{record_id}")
def update_record(record_id: int, record: schemas.RecordCreate, db: Session = Depends(get_db)):

    existing_record = db.query(models.FinancialRecord)\
        .filter(models.FinancialRecord.id == record_id).first()

    if not existing_record:
        raise HTTPException(status_code=404, detail="Record not found")

    existing_record.amount = record.amount
    existing_record.type = record.type
    existing_record.category = record.category
    existing_record.date = record.date
    existing_record.notes = record.notes

    db.commit()

    return {"message": "Record updated successfully"}


# DELETE RECORD
@router.delete("/records/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):

    record = db.query(models.FinancialRecord)\
        .filter(models.FinancialRecord.id == record_id).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(record)
    db.commit()

    return {"message": "Record deleted successfully"}