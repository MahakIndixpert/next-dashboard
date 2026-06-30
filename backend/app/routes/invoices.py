from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas, database

router = APIRouter(prefix="/invoices", tags=["invoices"])

@router.get("/", response_model=list[schemas.Invoice])
def get_invoices(include_deleted: bool = False, db: Session = Depends(database.SessionLocal)):
    return crud.get_invoices(db, include_deleted)

@router.post("/", response_model=schemas.Invoice)
def create_invoice(invoice: schemas.InvoiceCreate, db: Session = Depends(database.SessionLocal)):
    return crud.create_invoice(db, invoice)