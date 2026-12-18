from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/health")
def status():
    return {"status": "ok"}


from pydantic import BaseModel, Field

payments = {}


class PaymentCreate(BaseModel):
    debit_account: str
    credit_account: str
    amount: float = Field(gt=0)


@app.post("/payments", status_code=201)
def create_payment(data: PaymentCreate):
    payment_id = len(payments) + 1
    payments[payment_id] = {"id": payment_id, "status": "PENDING", **data.model_dump()}
    return payments[payment_id]


@app.get("/payments/{payment_id}")
def get_payment(payment_id: int):
    payment = payments.get(payment_id)

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment
