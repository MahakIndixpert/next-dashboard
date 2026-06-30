from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime

# customers
def get_customers(db: Session, include_deleted: bool = False):
    query = db.query(models.Customer)
    if not include_deleted:
        query = query.filter(models.Customer.deleted_at.is_(None))
    return query.all()

def create_customer(db: Session, customer: schemas.CustomerCreate):
    db_customer = models.Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def soft_delete_customer(db: Session, customer_id: int):
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if customer:
        customer.deleted_at = datetime.utcnow()
        db.commit()
        db.refresh(customer)
    return customer

def restore_customer(db: Session, customer_id: int):
    customer = db.query(models.Customer).filter(models.Customer.id == customer_id).first()
    if customer:
        customer.deleted_at = None
        db.commit()
        db.refresh(customer)
    return customer

# //invoices
def get_invoices(db: Session, include_deleted: bool = False):
    query = db.query(models.Invoice)
    if not include_deleted:
        query = query.filter(models.Invoice.deleted_at.is_(None))
    return query.all()

def create_invoice(db: Session, invoice: schemas.InvoiceCreate):
    db_invoice = models.Invoice(**invoice.dict())
    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)
    return db_invoice

# //payments
def get_payments(db: Session, include_deleted: bool = False):
    query = db.query(models.Payment)
    if not include_deleted:
        query = query.filter(models.Payment.deleted_at.is_(None))
    return query.all()

def create_payment(db: Session, payment: schemas.PaymentCreate):
    db_payment = models.Payment(**payment.dict())
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

def soft_delete_payment(db: Session, payment_id: int):
    payment = db.query(models.Payment).filter(models.Payment.id == payment_id).first()
    if payment:
        payment.deleted_at = datetime.utcnow()
        db.commit()
        db.refresh(payment)
    return payment

def restore_payment(db: Session, payment_id: int):
    payment = db.query(models.Payment).filter(models.Payment.id == payment_id).first()
    if payment:
        payment.deleted_at = None
        db.commit()
        db.refresh(payment)
    return payment