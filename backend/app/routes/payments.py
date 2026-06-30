from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas, database

router = APIRouter(prefix="/payments", tags=["payments"])

@router.get("/", response_model=list[schemas.Payment])
def get_payments(include_deleted: bool = False, db: Session = Depends(database.SessionLocal)):
    return crud.get_payments(db, include_deleted)

@router.post("/", response_model=schemas.Payment)
def create_payment(payment: schemas.PaymentCreate, db: Session = Depends(database.SessionLocal)):
    return crud.create_payment(db, payment)

@router.delete("/{payment_id}")
def soft_delete_payment(payment_id: int, db: Session = Depends(database.SessionLocal)):
    payment = crud.soft_delete_payment(db, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return {"message": "Payment soft deleted"}

@router.put("/{payment_id}/restore")
def restore_payment(payment_id: int, db: Session = Depends(database.SessionLocal)):
    payment = crud.restore_payment(db, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return {"message": "Payment restored"}