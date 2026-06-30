from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas, database

router = APIRouter(prefix="/customers", tags=["customers"])

@router.get("/", response_model=list[schemas.Customer])
def get_customers(include_deleted: bool = False, db: Session = Depends(database.SessionLocal)):
    return crud.get_customers(db, include_deleted)

@router.post("/", response_model=schemas.Customer)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(database.SessionLocal)):
    return crud.create_customer(db, customer)

@router.delete("/{customer_id}")
def soft_delete_customer(customer_id: int, db: Session = Depends(database.SessionLocal)):
    customer = crud.soft_delete_customer(db, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer soft deleted"}

@router.put("/{customer_id}/restore")
def restore_customer(customer_id: int, db: Session = Depends(database.SessionLocal)):
    customer = crud.restore_customer(db, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer restored"}