from fastapi import APIRouter, Request, HTTPException
import hmac
import hashlib
import os
from ..database import SessionLocal
from ..crud import create_payment
from ..schemas import PaymentCreate

router = APIRouter(prefix="/webhook", tags=["webhook"])

RAZORPAY_WEBHOOK_SECRET = os.getenv("RAZORPAY_WEBHOOK_SECRET")

@router.post("/")
async def razorpay_webhook(request: Request):
    body = await request.body()
    signature = request.headers.get("x-razorpay-signature")

    if RAZORPAY_WEBHOOK_SECRET:
        expected = hmac.new(
            RAZORPAY_WEBHOOK_SECRET.encode(),
            body,
            hashlib.sha256
        ).hexdigest()
        if not hmac.compare_digest(signature, expected):
            raise HTTPException(status_code=403, detail="Invalid signature")

    payload = await request.json()
    event = payload.get("event")
    print("Webhook event:", event)

    # Handle payment.captured event
    if event == "payment.captured":
        payment_data = payload["payload"]["payment"]["entity"]
        # Create a payment record in DB
        payment_info = {
            "customer_id": 1,  # You can map from receipt or custom field
            "amount": payment_data["amount"] / 100,  # Convert paise to rupees
            "currency": payment_data["currency"],
            "status": "completed",
            "payment_method": payment_data.get("method"),
            "transaction_id": payment_data["id"],
            "description": f"Order {payment_data.get('order_id')}"
        }
        db = SessionLocal()
        new_payment = create_payment(db, PaymentCreate(**payment_info))
        db.close()
        print(f"✅ Payment saved in DB (ID: {new_payment.id})")

    return {"status": "ok", "event": event}