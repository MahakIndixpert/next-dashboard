from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import customers, invoices, payments, webhook

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Dashboard API")

app.include_router(customers.router)
app.include_router(invoices.router)
app.include_router(payments.router)
app.include_router(webhook.router)

@app.get("/")
def root():
    return {"message": "Dashboard API"}