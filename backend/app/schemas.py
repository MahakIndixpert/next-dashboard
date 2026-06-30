from pydantic import BaseModel
from datetime import datetime


# Customer
class CustomerBase(BaseModel):
    name: str
    email: str
    address: str


class CustomerCreate(CustomerBase):
    pass


class Customer(CustomerBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Invoice
class InvoiceBase(BaseModel):
    customer_id: int
    amount: float
    status: str
    date: datetime


class InvoiceCreate(InvoiceBase):
    pass


class Invoice(InvoiceBase):
    id: int

    class Config:
        from_attributes = True


# //payment
class PaymentBase(BaseModel):
    customer_id: int
    amount: float
    currency: str = "USD"
    status: str


class PaymentCreate(PaymentBase):
    pass


class Payment(PaymentBase):
    id: int

    class Config:
        from_attributes = True