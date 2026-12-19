from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from payments_api.database import create_table, get_connection

app = FastAPI()
create_table()


class PaymentCreate(BaseModel):
    debit_account: str
    credit_account: str
    amount: float = Field(gt=0)


@app.get("/health")
def status():
    return {"status": "ok"}


@app.post("/payments", status_code=201)
def create_payment(data: PaymentCreate):
    connection = get_connection()
    cursor = connection.execute(
        "INSERT INTO payments (debit_account, credit_account, amount, status) VALUES (?, ?, ?, ?)",
        (data.debit_account, data.credit_account, data.amount, "PENDING"),
    )
    connection.commit()
    connection.close()
    return {"id": cursor.lastrowid, "status": "PENDING", **data.model_dump()}


@app.get("/payments/{payment_id}")
def get_payment(payment_id: int):
    connection = get_connection()
    row = connection.execute(
        "SELECT * FROM payments WHERE id = ?", (payment_id,)
    ).fetchone()
    connection.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Payment not found")
    return dict(row)
